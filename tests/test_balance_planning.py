import unittest
from pathlib import Path

from lupa.luajit21 import LuaRuntime


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "gamedata" / "scripts" / "mags_autoload_mcm.script"


def load_autoload_script(lua):
    lua.execute(SCRIPT.read_text(encoding="utf-8"))


class BalancePlanningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lua = LuaRuntime(unpack_returned_tuples=True)
        cls.lua.execute(
            """
            DIK_keys = {
                DIK_B = 48, DIK_N = 49, DIK_C = 50, DIK_K = 37,
                DIK_LMENU = 56, DIK_LCONTROL = 29, DIK_LSHIFT = 42,
                DIK_RMENU = 184, DIK_RCONTROL = 157, DIK_RSHIFT = 54
            }
            printf = function() end
            MAGS_AUTOLOAD_TEST = true
            weapon_data = {}
            refill_marked_mode = 0
            stack = {
                peek = function(items) return items[#items] end
            }
            magazines = {
                get_dominant_round = function(rounds)
                    local counts, best, best_count = {}, nil, 0
                    for i = 1, #rounds do
                        local section = rounds[i]
                        counts[section] = (counts[section] or 0) + 1
                    end
                    for section, count in pairs(counts) do
                        if count > best_count then
                            best, best_count = section, count
                        end
                    end
                    return best
                end
            }
            priler_ammo_classifier = {
                in_group = function(section, mark) return section == mark end
            }
            compatible_by_section = {}
            magazine_binder = {
                get_data = function(id) return weapon_data[id] end,
                get_magazine_caliber = function(weapon)
                    if type(weapon) == "string" then return compatible_by_section[weapon] end
                    return weapon.compatible
                end
            }
            mag_marks = { get_mark = function() return nil end }
            ui_mcm = {
                get = function(path)
                    if path == "mags_autoload/ma_autoload/marked_mode" then
                        return refill_marked_mode
                    end
                end
            }
            objects_by_id = {}
            db = { actor = { id = function() return 0 end } }
            function db.actor:id() return 0 end
            level = {
                object_by_id = function(id) return objects_by_id[id] end
            }

            function make_refill_weapon(id, data, compatible)
                local weapon = { value = id, compatible = compatible }
                function weapon:id() return self.value end
                function weapon:parent() return db.actor end
                weapon_data[id] = data
                if data.section then compatible_by_section[data.section] = compatible end
                objects_by_id[id] = weapon
                return weapon
            end

            function make_mag(id, capacity, rounds)
                local mag = { value = id }
                function mag:id() return self.value end
                objects_by_id[id] = mag
                return { mag = mag, capacity = capacity, rounds = rounds }
            end

            next_box_id = 1000
            function make_box(count)
                local box = { count = count, value = next_box_id }
                next_box_id = next_box_id + 1
                function box:id() return self.value end
                function box:ammo_get_count() return self.count end
                function box:parent() return db.actor end
                objects_by_id[box.value] = box
                return box
            end

            """
        )
        load_autoload_script(cls.lua)
        cls.api = cls.lua.globals().MAGS_AUTOLOAD_TEST_API

    def rounds(self, section, count):
        return self.lua.eval(
            "function(section, count) local t = {}; for i = 1, count do t[i] = section end; return t end"
        )(section, count)

    def test_equal_split_keeps_existing_remainder_assignment(self):
        mags = self.lua.table_from(
            [
                self.lua.globals().make_mag(1, 30, self.rounds("fmj", 29)),
                self.lua.globals().make_mag(2, 30, self.rounds("fmj", 30)),
            ]
        )

        targets = self.api.balance_planner.distribute_evenly(59, mags)

        self.assertEqual((targets[1], targets[2]), (29, 30))

    def test_distribution_respects_each_magazine_capacity(self):
        mags = self.lua.table_from(
            [
                self.lua.globals().make_mag(1, 2, self.rounds("fmj", 0)),
                self.lua.globals().make_mag(2, 5, self.rounds("fmj", 0)),
            ]
        )

        targets = self.api.balance_planner.distribute_evenly(8, mags)

        self.assertEqual((targets[1], targets[2]), (2, 5))

    def test_unload_plan_returns_only_surplus_rounds_to_stock(self):
        mags = self.lua.table_from(
            [
                self.lua.globals().make_mag(1, 30, self.rounds("fmj", 20)),
                self.lua.globals().make_mag(2, 30, self.rounds("fmj", 30)),
            ]
        )
        group = self.lua.table_from(
            {
                "key": "fmj",
                "sections": self.lua.table_from(["fmj"]),
                "mags": mags,
            }
        )
        groups = self.lua.table_from([group])
        ammo_counts = self.lua.table_from({"fmj": 0})

        unload_plan, expected_ammo = self.api.balance_planner.create_unload_plan(
            groups, ammo_counts
        )

        self.assertEqual(len(unload_plan), 1)
        self.assertEqual(len(unload_plan[1]["sections"]), 5)
        self.assertEqual(unload_plan[1]["target"]["balance_target_count"], 25)
        self.assertEqual(expected_ammo["fmj"], 5)

    def test_load_plan_uses_preferred_ammo_then_available_group_stock(self):
        preferred = self.lua.globals().make_mag(2, 30, self.rounds("fmj", 0))
        preferred["balance_target_count"] = 3
        preferred["preferred_ammo"] = "ap"
        other = self.lua.globals().make_mag(1, 30, self.rounds("fmj", 0))
        other["balance_target_count"] = 2
        group = self.lua.table_from(
            {
                "sections": self.lua.table_from(["ap", "fmj"]),
                "mags": self.lua.table_from([preferred, other]),
            }
        )
        current_counts = self.lua.table()
        current_counts[preferred] = 1
        current_counts[other] = 0
        available = self.lua.table_from({"ap": 1, "fmj": 3})

        targets = self.api.balance_planner.create_load_plan(
            self.lua.table_from([group]), available, current_counts
        )

        self.assertEqual(targets[1]["mag"]["value"], 1)
        self.assertEqual(targets[2]["mag"]["value"], 2)
        self.assertEqual(preferred["balance_plan"][1], "ap")
        self.assertEqual(preferred["balance_plan"][2], "fmj")
        self.assertEqual(other["balance_plan"][1], "fmj")
        self.assertEqual(other["balance_plan"][2], "fmj")

    def test_load_plan_rejects_insufficient_ammo(self):
        target = self.lua.globals().make_mag(1, 30, self.rounds("fmj", 0))
        target["balance_target_count"] = 2
        group = self.lua.table_from(
            {
                "sections": self.lua.table_from(["fmj"]),
                "mags": self.lua.table_from([target]),
            }
        )
        current_counts = self.lua.table()
        current_counts[target] = 0

        plan = self.api.balance_planner.create_load_plan(
            self.lua.table_from([group]),
            self.lua.table_from({"fmj": 1}),
            current_counts,
        )

        self.assertIsNone(plan)

    def test_mixed_and_exact_ammo_modes_form_different_groups(self):
        mags = self.lua.table_from(
            [
                self.lua.globals().make_mag(1, 30, self.rounds("fmj", 2)),
                self.lua.globals().make_mag(2, 30, self.rounds("ap", 2)),
            ]
        )
        candidates = self.lua.table_from(
            [
                self.lua.table_from(
                    {
                        "mag": mags[1]["mag"],
                        "mark": None,
                        "compatible": self.lua.table_from(["ap", "fmj"]),
                        "rounds": mags[1]["rounds"],
                        "capacity": 30,
                    }
                ),
                self.lua.table_from(
                    {
                        "mag": mags[2]["mag"],
                        "mark": None,
                        "compatible": self.lua.table_from(["ap", "fmj"]),
                        "rounds": mags[2]["rounds"],
                        "capacity": 30,
                    }
                ),
            ]
        )
        stock = self.lua.table_from({"ap": 10, "fmj": 10})

        exact_groups, exact_selected = self.api.balance_planner.build_groups(
            candidates, stock, False
        )
        mixed_groups, mixed_selected = self.api.balance_planner.build_groups(
            candidates, stock, True
        )

        self.assertEqual(len(exact_groups), 2)
        self.assertEqual(len(exact_selected), 2)
        self.assertEqual(len(mixed_groups), 1)
        self.assertEqual(len(mixed_selected), 2)

    def test_empty_magazine_joins_exact_group_when_ammo_is_available(self):
        loaded = self.lua.globals().make_mag(1, 30, self.rounds("fmj", 2))
        empty = self.lua.globals().make_mag(2, 30, self.rounds("fmj", 0))
        candidates = self.lua.table_from(
            [
                self.lua.table_from(
                    {
                        "mag": loaded["mag"],
                        "mark": None,
                        "compatible": self.lua.table_from(["ap", "fmj"]),
                        "rounds": loaded["rounds"],
                        "capacity": 30,
                    }
                ),
                self.lua.table_from(
                    {
                        "mag": empty["mag"],
                        "mark": None,
                        "compatible": self.lua.table_from(["ap", "fmj"]),
                        "rounds": empty["rounds"],
                        "capacity": 30,
                    }
                ),
            ]
        )
        stock = self.lua.table_from({"fmj": 10, "ap": 0})

        groups, selected = self.api.balance_planner.build_groups(
            candidates, stock, False
        )

        self.assertEqual(len(groups), 1)
        self.assertEqual(len(selected), 2)
        self.assertEqual(groups[1]["key"], "fmj")

    def test_empty_marked_magazine_uses_only_marked_ammo_class(self):
        empty = self.lua.globals().make_mag(1, 30, self.rounds("fmj", 0))
        candidates = self.lua.table_from(
            [
                self.lua.table_from(
                    {
                        "mag": empty["mag"],
                        "mark": "fmj",
                        "compatible": self.lua.table_from(["ap", "fmj"]),
                        "rounds": empty["rounds"],
                        "capacity": 30,
                    }
                )
            ]
        )
        stock = self.lua.table_from({"fmj": 3, "ap": 100})

        groups, selected = self.api.balance_planner.build_groups(
            candidates, stock, False
        )

        self.assertEqual(len(groups), 1)
        self.assertEqual(len(selected), 1)
        self.assertEqual(groups[1]["sections"][1], "fmj")

    def test_refill_selects_marked_ammo_for_an_empty_marked_magazine(self):
        weapon = self.lua.globals().make_refill_weapon(
            10,
            self.lua.table_from({"section": "test_mag", "loaded": self.lua.table(), "mark": "fmj"}),
            self.lua.table_from(["ap", "fmj"]),
        )
        boxes = self.lua.table_from(
            {"fmj": self.lua.table_from([self.lua.globals().make_box(2)]),
             "ap": self.lua.table_from([self.lua.globals().make_box(20)])}
        )

        target, reason = self.api.select_weapon_refill_target(
            weapon, self.lua.globals().weapon_data[10], boxes
        )

        self.assertIsNone(reason)
        self.assertEqual(target["ammo_section"], "fmj")

    def test_refill_skips_empty_unmarked_magazines(self):
        weapon = self.lua.globals().make_refill_weapon(
            11,
            self.lua.table_from({"section": "test_mag", "loaded": self.lua.table()}),
            self.lua.table_from(["fmj"]),
        )
        boxes = self.lua.table_from(
            {"fmj": self.lua.table_from([self.lua.globals().make_box(2)])}
        )

        target, reason = self.api.select_weapon_refill_target(
            weapon, self.lua.globals().weapon_data[11], boxes
        )

        self.assertIsNone(target)
        self.assertEqual(reason, "empty_unmarked")

    def test_refill_respects_mark_conflict_setting(self):
        weapon = self.lua.globals().make_refill_weapon(
            12,
            self.lua.table_from(
                {
                    "section": "test_mag",
                    "loaded": self.lua.table_from(["ap"]),
                    "mark": "fmj",
                }
            ),
            self.lua.table_from(["ap", "fmj"]),
        )
        boxes = self.lua.table_from(
            {"fmj": self.lua.table_from([self.lua.globals().make_box(2)])}
        )

        target, reason = self.api.select_weapon_refill_target(
            weapon, self.lua.globals().weapon_data[12], boxes
        )
        self.assertIsNone(target)
        self.assertEqual(reason, "mark_conflict")

        self.lua.globals().refill_marked_mode = 1
        target, reason = self.api.select_weapon_refill_target(
            weapon, self.lua.globals().weapon_data[12], boxes
        )
        self.assertIsNone(reason)
        self.assertEqual(target["ammo_section"], "fmj")


class AutoloadQueueTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime(unpack_returned_tuples=True)
        self.lua.execute(
            """
            DIK_keys = {
                DIK_B = 48, DIK_N = 49, DIK_C = 50, DIK_K = 37, DIK_L = 37,
                DIK_LMENU = 56, DIK_LCONTROL = 29, DIK_LSHIFT = 42,
                DIK_RMENU = 184, DIK_RCONTROL = 157, DIK_RSHIFT = 54
            }
            printf = function() end
            MAGS_AUTOLOAD_TEST = true
            clock = 0
            inventory_mode = 1
            key_states = {}
            inventory = {}
            items_by_id = {}
            capacities = { test_mag = 3 }
            released_objects = {}
            ui_messages = {}

            function time_global() return clock end
            function set_clock(value) clock = value end
            function set_inventory_mode(value) inventory_mode = value end
            function key_state(key) return key_states[key] or 0 end
            function set_key_state(key, value) key_states[key] = value end
            function alife_object(id) return { value = id } end
            function alife_release(item) released_objects[item.value] = true end
            function IsMoveState() return false end
            function IsAmmo(item) return item.kind == "ammo" end
            function IsWeapon(item) return item.kind == "weapon" end
            function SYS_GetParam(_, section, name)
                if name == "max_mag_size" then return capacities[section] end
            end
            EDDListType = { iActorBag = 1, iActorSlot = 2 }

            stack = {
                peek = function(items) return items[#items] end,
                push = function(items, value) items[#items + 1] = value end
            }
            magazines = {
                get_dominant_round = function(rounds) return rounds[#rounds] end,
                get_mag_time = function() return 0.1 end,
                action_in_progress = function() return false end,
                inventory_refresh = function() end,
                timed_refresh = function() end
            }
            magazine_binder = {
                is_magazine = function(item) return item.kind == "mag" end,
                is_carried_mag = function() return true end,
                get_data = function(id)
                    local item = items_by_id[id]
                    return item and item.data
                end,
                set_data = function(id, data) items_by_id[id].data = data end,
                get_magazine_caliber = function() return { "fmj" } end,
                is_supported_weapon = function(item) return item.kind == "weapon" end
            }
            db = {
                actor = {
                    iterate_inventory = function(self, callback)
                        for i = 1, #inventory do callback(self, inventory[i]) end
                    end,
                    active_item = function() return nil end,
                    active_slot = function() return 0 end,
                    activate_slot = function() end,
                    alive = function() return true end
                }
            }
            function db.actor:id() return 0 end
            level = { object_by_id = function(id) return items_by_id[id] end }
            actor_menu = {
                get_last_mode = function() return inventory_mode end,
                set_msg = function(_, message)
                    ui_messages[#ui_messages + 1] = message
                end
            }
            ui_mcm = { get = function(path)
                if path == "mags_autoload/ma_reports/report_mode" then return 2 end
                return nil
            end }
            utils_obj = { play_sound = function() end }

            function make_test_mag(id, section, rounds)
                local mag = {
                    kind = "mag",
                    value = id,
                    magazine_section = section,
                    data = { section = section, loaded = rounds }
                }
                function mag:id() return self.value end
                function mag:section() return self.magazine_section end
                function mag:parent() return db.actor end
                items_by_id[id] = mag
                inventory[#inventory + 1] = mag
                return mag
            end

            function make_test_ammo(id, section, count)
                local box = { kind = "ammo", value = id, ammo_section = section, count = count }
                function box:id() return self.value end
                function box:section() return self.ammo_section end
                function box:ammo_get_count() return self.count end
                function box:ammo_set_count(value) self.count = value end
                function box:parent() return db.actor end
                items_by_id[id] = box
                inventory[#inventory + 1] = box
                return box
            end
            """
        )
        load_autoload_script(self.lua)
        self.api = self.lua.globals().MAGS_AUTOLOAD_TEST_API

    def test_non_aml_autoload_fills_magazine_and_finishes_queue(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)

        self.api.autoload_all()
        self.assertTrue(self.api.queue_active())

        for timestamp in (100, 200, 300):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])
        self.assertFalse(self.api.queue_active())

    def test_refill_key_ejects_tops_up_and_reloads_the_active_weapon_magazine(self):
        self.lua.execute(
            """
            local weapon = {
                kind = "weapon",
                value = 10,
                weapon_section = "test_weapon",
                state = 0
            }
            function weapon:id() return self.value end
            function weapon:section() return self.weapon_section end
            function weapon:get_state() return self.state end
            function weapon:switch_state(value) self.state = value end
            active_weapon = weapon
            items_by_id[10] = weapon
            weapon.data = {
                section = "test_mag",
                loaded = { "fmj" },
                is_weapon = true
            }
            active_slot = 4
            db.actor.active_item = function() return active_weapon end
            db.actor.active_slot = function() return active_slot end
            db.actor.activate_slot = function(self, slot)
                active_slot = slot
                active_weapon = slot == 4 and weapon or nil
                if active_weapon then weapon.state = 0 end
            end
            magazines.action_start_reload = function() magazine_action_active = true end
            magazines.do_interrupt_reload = function() magazine_action_active = false end
            magazines.action_in_progress = function() return magazine_action_active or false end
            magazines.eject_magazine = function(current_weapon)
                local old_data = current_weapon.data
                old_data.is_weapon = false
                local magazine = {
                    kind = "mag",
                    value = 11,
                    magazine_section = old_data.section,
                    data = old_data
                }
                function magazine:id() return self.value end
                function magazine:section() return self.magazine_section end
                function magazine:parent() return db.actor end
                items_by_id[11] = magazine
                inventory[#inventory + 1] = magazine
                current_weapon.data = { section = "no_mag", loaded = {}, is_weapon = true }
                return 11
            end
            magazines.on_item_drag_dropped = function(magazine, current_weapon)
                current_weapon.data = magazine.data
                current_weapon.data.is_weapon = true
                magazine.data = nil
                items_by_id[11] = nil
            end
            magazines.load_weapon = magazines.on_item_drag_dropped
            level = {
                object_by_id = function(id) return items_by_id[id] end
            }
            """
        )
        ammo = self.lua.globals().make_test_ammo(12, "fmj", 2)

        self.api.on_key_press(37)
        self.assertFalse(self.api.queue_active())

        for timestamp in (0, 150, 151, 152, 252, 352, 353, 354):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        weapon = self.lua.globals().items_by_id[10]
        self.assertEqual(
            len(weapon["data"]["loaded"]),
            3,
            f"messages={list(self.lua.globals().ui_messages.values())}, "
            f"active_slot={self.lua.globals().active_slot}",
        )
        self.assertEqual(ammo["count"], 1)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])
        self.assertFalse(self.api.queue_active())
        self.assertIsNone(self.lua.globals().items_by_id[11])

    def test_immersive_check_blocks_eject_until_check_window_ends(self):
        self.lua.execute(
            """
            local weapon = {
                kind = "weapon",
                value = 20,
                weapon_section = "test_weapon",
                state = 2,
                data = { section = "test_mag", loaded = { "fmj" }, is_weapon = true }
            }
            function weapon:id() return self.value end
            function weapon:section() return self.weapon_section end
            function weapon:get_state() return self.state end
            function weapon:switch_state(value) self.state = value end
            function weapon:parent() return db.actor end
            active_weapon = weapon
            active_slot = 4
            items_by_id[20] = weapon
            db.actor.active_item = function() return active_weapon end
            db.actor.active_slot = function() return active_slot end
            db.actor.activate_slot = function(self, slot)
                active_slot = slot
                active_weapon = slot == 4 and weapon or nil
            end
            level = { object_by_id = function(id) return items_by_id[id] end }
            ui_mcm.get = function(path)
                if path == "mags_autoload/ma_reports/report_mode" then return 2 end
                if path == "mags_autoload/ma_autoload/weapon_refill_immersive_check" then
                    return true
                end
            end
            MagCheckUI = {}
            ammo_check_calls = 0
            check_started = false
            magazines.eject_magazine = function()
                eject_calls = (eject_calls or 0) + 1
            end
            magazines.load_weapon = function() end
            magazines.action_start_reload = function() end
            magazines.do_interrupt_reload = function() end
            ammo_check_mcm = {
                check_Ammo = function()
                    ammo_check_calls = ammo_check_calls + 1
                    check_started = true
                end,
                is_check_animating = function() return check_started and clock < 100 end,
                check_anim_ends_at = function() return check_started and 100 or 0 end
            }
            """
        )
        self.lua.globals().make_test_ammo(21, "fmj", 2)

        self.api.on_key_press(37)
        self.api.on_update()
        self.assertEqual(self.lua.globals().ammo_check_calls, 1)
        self.assertEqual(self.lua.globals().eject_calls or 0, 0)

        self.lua.globals().set_clock(10)
        self.api.on_update()
        self.assertEqual(self.lua.globals().ammo_check_calls, 1)

        self.lua.globals().set_clock(1099)
        self.api.on_update()
        self.assertEqual(self.lua.globals().eject_calls or 0, 0)

        self.lua.globals().set_clock(1100)
        self.api.on_update()
        self.assertEqual(self.lua.globals().eject_calls or 0, 0)
        self.api.on_update()
        self.assertEqual(self.lua.globals().eject_calls, 1)

    def test_repressing_autoload_key_cancels_active_queue(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)

        self.api.on_key_press(48)
        self.assertTrue(self.api.queue_active())

        self.lua.globals().set_key_state(48, 1)
        self.api.on_update()
        self.lua.globals().set_key_state(48, 0)
        self.lua.globals().set_clock(50)
        self.api.on_update()
        self.lua.globals().set_clock(200)
        self.api.on_key_press(48)

        self.assertFalse(self.api.queue_active())
        self.assertEqual(len(mag["data"]["loaded"]), 2)
        self.assertEqual(ammo["count"], 1)
        messages = self.lua.globals().ui_messages
        self.assertIn("cancelled by key", messages[len(messages)])

    def test_key_poll_triggers_on_press_edge_and_cancels_after_release(self):
        first = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        second = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(3, "fmj", 4)

        self.lua.globals().set_key_state(48, 1)
        self.lua.globals().set_clock(0)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())

        for timestamp in (100, 200):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(first["data"]["loaded"]), 3)
        self.assertEqual(len(second["data"]["loaded"]), 1)
        self.assertTrue(self.api.queue_active())

        self.lua.globals().set_key_state(48, 0)
        self.lua.globals().set_clock(250)
        self.api.on_update()
        self.lua.globals().set_key_state(48, 1)
        self.lua.globals().set_clock(300)
        self.api.on_update()

        self.assertEqual(len(second["data"]["loaded"]), 2)
        self.assertEqual(ammo["count"], 1)
        self.assertFalse(self.api.queue_active())

    def test_non_aml_queue_continues_after_inventory_closes(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)

        self.api.autoload_all()
        self.lua.globals().set_inventory_mode(0)
        self.lua.globals().set_clock(100)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())
        self.assertEqual(len(mag["data"]["loaded"]), 2)

        self.lua.globals().set_clock(200)
        self.api.on_update()

        self.assertFalse(self.api.queue_active())
        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])

    def test_autoload_waits_for_current_magazine_action_before_starting(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)
        self.lua.execute(
            """
            magazine_action_active = true
            magazines.action_in_progress = function() return magazine_action_active end
            """
        )

        self.api.autoload_all()
        self.lua.globals().set_clock(50)
        self.api.on_update()
        self.assertFalse(self.api.queue_active())

        self.lua.execute("magazine_action_active = false")
        for timestamp in (100, 200, 300, 400):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])
        self.assertFalse(self.api.queue_active())

    def test_aml_autoload_uses_driver_and_restores_animation_speeds(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)
        self.lua.execute(
            """
            test_driver = { is_animating = function() return false end }
            aml_load_calls = 0
            aml_speed_calls = {}
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.action_start_magload = function() end
            magazines.begin_round_loop = function() end
            magazines.begin_mag_load = function(mag, box)
                local data = magazine_binder.get_data(mag:id())
                if #data.loaded >= capacities[mag:section()] or box:ammo_get_count() <= 0 then
                    return false
                end
                stack.push(data.loaded, box:section())
                box:ammo_set_count(box:ammo_get_count() - 1)
                magazine_binder.set_data(mag:id(), data)
                aml_load_calls = aml_load_calls + 1
                return true
            end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function(load, unload)
                    aml_speed_calls[#aml_speed_calls + 1] = { load, unload }
                end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            ui_mcm.get = function(key)
                if key == "mags_autoload/ma_reports/report_mode" then return 2 end
                if key == "mags_autoload/ma_autoload/speed" then return 2 end
                if key == "magazines/aml_compat/aml_anim_load_speed" then return 1.5 end
                if key == "magazines/aml_compat/aml_anim_unload_speed" then return 0.5 end
            end
            """
        )

        self.api.autoload_all()
        for timestamp in (0, 100, 200):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertEqual(ammo["count"], 0)
        self.assertEqual(self.lua.globals().aml_load_calls, 2)
        self.assertEqual(len(self.lua.globals().aml_speed_calls), 2)
        self.assertEqual(
            (
                self.lua.globals().aml_speed_calls[1][1],
                self.lua.globals().aml_speed_calls[1][2],
            ),
            (3.0, 1.0),
        )
        self.assertEqual(
            (
                self.lua.globals().aml_speed_calls[2][1],
                self.lua.globals().aml_speed_calls[2][2],
            ),
            (1.5, 0.5),
        )
        self.assertFalse(self.api.queue_active())

    def test_cancelling_active_aml_load_accounts_round_and_interrupts_driver(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)
        self.lua.execute(
            """
            test_driver = { is_animating = function() return true end }
            aml_interrupts = 0
            aml_speed_calls = {}
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.action_start_magload = function() end
            magazines.begin_round_loop = function() end
            magazines.begin_mag_load = function(mag, box)
                local data = magazine_binder.get_data(mag:id())
                stack.push(data.loaded, box:section())
                box:ammo_set_count(box:ammo_get_count() - 1)
                magazine_binder.set_data(mag:id(), data)
                return true
            end
            magazines.do_interrupt = function() aml_interrupts = aml_interrupts + 1 end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function(load, unload)
                    aml_speed_calls[#aml_speed_calls + 1] = { load, unload }
                end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            """
        )

        self.api.autoload_all()
        self.lua.globals().set_clock(0)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())

        self.lua.globals().set_clock(200)
        self.api.on_key_press(48)

        self.assertFalse(self.api.queue_active())
        self.assertEqual(len(mag["data"]["loaded"]), 2)
        self.assertEqual(ammo["count"], 1)
        self.assertEqual(self.lua.globals().aml_interrupts, 1)
        self.assertEqual(len(self.lua.globals().aml_speed_calls), 2)
        messages = self.lua.globals().ui_messages
        self.assertIn("cancelled by key", messages[len(messages)])
        self.assertIn("(+1 rounds): 2/3", messages[len(messages)])

    def test_aml_queue_resumes_after_transient_field_action_interruption(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)
        self.lua.execute(
            """
            test_driver_active = false
            test_driver = {
                is_animating = function() return test_driver_active end
            }
            magazine_action_active = false
            aml_load_calls = 0
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.action_in_progress = function() return magazine_action_active end
            magazines.action_start_magload = function() end
            magazines.begin_round_loop = function() end
            magazines.begin_mag_load = function(target, box)
                local data = magazine_binder.get_data(target:id())
                stack.push(data.loaded, box:section())
                box:ammo_set_count(box:ammo_get_count() - 1)
                magazine_binder.set_data(target:id(), data)
                magazine_action_active = true
                test_driver_active = true
                aml_load_calls = aml_load_calls + 1
                return true
            end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function() end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            IsMoveState = function() return false end
            mag_field_load = {
                busy_hands_tick = function()
                    magazine_action_active = false
                    test_driver_active = false
                    return "interrupted"
                end
            }
            """
        )

        self.api.autoload_all()
        self.lua.globals().set_clock(0)
        self.api.on_update()
        self.assertEqual(self.lua.globals().aml_load_calls, 1)

        self.lua.globals().set_inventory_mode(0)
        self.lua.globals().set_clock(50)
        self.api.on_update()
        self.lua.globals().set_clock(100)
        self.lua.globals().mag_field_load.busy_hands_tick()
        self.api.on_update()
        self.assertTrue(self.api.queue_active())
        self.assertEqual(self.lua.globals().aml_load_calls, 1)

        self.lua.globals().set_clock(599)
        self.api.on_update()
        self.assertEqual(self.lua.globals().aml_load_calls, 1)
        self.lua.globals().set_clock(750)
        self.api.on_update()
        self.assertEqual(self.lua.globals().aml_load_calls, 2)

        self.lua.globals().set_clock(760)
        self.lua.globals().mag_field_load.busy_hands_tick()
        self.lua.globals().set_clock(770)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())
        self.lua.globals().set_clock(1259)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())
        self.lua.globals().set_clock(1260)
        self.api.on_update()

        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertEqual(ammo["count"], 0)
        self.assertFalse(self.api.queue_active())

    def test_aml_balance_loads_planned_rounds_and_finishes(self):
        mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(2, "fmj", 2)
        self.lua.execute(
            """
            test_driver = { is_animating = function() return false end }
            balance_aml_loads = 0
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.load_one_round = function() return true end
            magazines.unload_one_round = function() return true end
            magazines.action_start_magload = function() end
            magazines.action_in_progress = function() return false end
            magazines.begin_round_loop = function() end
            magazines.get_mag_time = function() return 0.1 end
            magazines.do_interrupt = function() end
            magazines.begin_mag_load = function(target, box)
                local data = magazine_binder.get_data(target:id())
                while #data.loaded < capacities[target:section()]
                    and box:ammo_get_count() > 0
                do
                    stack.push(data.loaded, box:section())
                    box:ammo_set_count(box:ammo_get_count() - 1)
                    balance_aml_loads = balance_aml_loads + 1
                end
                magazine_binder.set_data(target:id(), data)
                return true
            end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function() end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            """
        )

        self.api.start_balance()
        for timestamp in (0, 100, 200, 300):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(mag["data"]["loaded"]), 3)
        self.assertEqual(ammo["count"], 0)
        self.assertEqual(self.lua.globals().balance_aml_loads, 2)
        self.assertFalse(self.api.queue_active())

    def test_aml_balance_unloads_surplus_then_reloads_to_equalize(self):
        first = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        second = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj", "fmj", "fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(3, "fmj", 0)
        self.lua.globals().ammo_box = ammo
        self.lua.execute(
            """
            test_driver = { is_animating = function() return false end }
            balance_aml_loads = 0
            balance_aml_unloads = 0
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.load_one_round = function() return true end
            magazines.unload_one_round = function() return true end
            magazines.action_start_magload = function() end
            magazines.action_in_progress = function() return false end
            magazines.get_mag_time = function() return 0.1 end
            magazines.do_interrupt = function() end
            magazines.begin_round_loop = function(target, unload)
                local data = magazine_binder.get_data(target:id())
                if unload then
                    table.remove(data.loaded)
                    ammo_box:ammo_set_count(ammo_box:ammo_get_count() + 1)
                    balance_aml_unloads = balance_aml_unloads + 1
                end
                magazine_binder.set_data(target:id(), data)
            end
            magazines.begin_mag_load = function(target, box)
                local data = magazine_binder.get_data(target:id())
                while #data.loaded < capacities[target:section()]
                    and box:ammo_get_count() > 0
                do
                    stack.push(data.loaded, box:section())
                    box:ammo_set_count(box:ammo_get_count() - 1)
                    balance_aml_loads = balance_aml_loads + 1
                end
                magazine_binder.set_data(target:id(), data)
                return true
            end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function() end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            """
        )

        self.api.start_balance()
        for timestamp in (0, 100, 400, 500, 600, 700):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(first["data"]["loaded"]), 2)
        self.assertEqual(len(second["data"]["loaded"]), 2)
        self.assertEqual(ammo["count"], 0)
        self.assertEqual(self.lua.globals().balance_aml_unloads, 1)
        self.assertEqual(self.lua.globals().balance_aml_loads, 1)
        self.assertFalse(self.api.queue_active())

    def test_non_aml_balance_fills_magazines_to_equal_targets(self):
        first = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        second = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj", "fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(3, "fmj", 3)

        self.api.start_balance()
        for timestamp in (0, 0, 100, 200, 300):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(first["data"]["loaded"]), 3)
        self.assertEqual(len(second["data"]["loaded"]), 3)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])
        self.assertFalse(self.api.queue_active())

    def test_non_aml_balance_unloads_only_surplus_before_reloading(self):
        first = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        second = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj", "fmj", "fmj"])
        )
        ammo = self.lua.globals().make_test_ammo(3, "fmj", 0)
        self.lua.globals().ammo_box = ammo
        self.lua.execute(
            """
            magazine_action_active = false
            magazines.action_in_progress = function() return magazine_action_active end
            magazines.action_start_magload = function() magazine_action_active = true end
            magazines.do_interrupt = function() magazine_action_active = false end
            magazines.get_mag_time = function() return 0.1 end
            magazines.unload_one_round = function(mag)
                local data = magazine_binder.get_data(mag:id())
                table.remove(data.loaded)
                ammo_box:ammo_set_count(ammo_box:ammo_get_count() + 1)
            end
            """
        )

        self.api.start_balance()
        for timestamp in (0, 300, 300, 400):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(first["data"]["loaded"]), 2)
        self.assertEqual(len(second["data"]["loaded"]), 2)
        self.assertTrue(self.lua.globals().released_objects[ammo["value"]])
        self.assertFalse(self.api.queue_active())

    def test_non_aml_unload_all_only_unloads_magazines_outside_loadout(self):
        loadout_mag = self.lua.globals().make_test_mag(
            1, "test_mag", self.lua.table_from(["fmj"])
        )
        spare_mag = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj", "fmj"])
        )
        self.lua.execute(
            """
            magazine_binder.is_carried_mag = function(id) return id == 1 end
            magazine_action_active = false
            magazines.action_in_progress = function() return magazine_action_active end
            magazines.get_mag_time = function() return 0.1 end
            magazines.action_start_magload = function() magazine_action_active = true end
            magazines.do_interrupt = function() magazine_action_active = false end
            unload_calls = {}
            magazines.unload_one_round = function(mag)
                unload_calls[#unload_calls + 1] = mag:id()
                local data = magazine_binder.get_data(mag:id())
                table.remove(data.loaded)
            end
            """
        )

        self.api.start_unload_all()
        self.assertTrue(self.api.queue_active())
        for timestamp in (0, 100, 200):
            self.lua.globals().set_clock(timestamp)
            self.api.on_update()

        self.assertEqual(len(loadout_mag["data"]["loaded"]), 1)
        self.assertEqual(len(spare_mag["data"]["loaded"]), 0)
        self.assertEqual(list(self.lua.globals().unload_calls.values()), [2, 2])
        self.assertFalse(self.api.queue_active())
        messages = self.lua.globals().ui_messages
        self.assertIn("unloaded 1 magazines, 2 rounds", messages[len(messages)])

    def test_sprint_continue_preserves_manual_aml_unload_only_for_sprint_cancel(self):
        self.lua.execute(
            """
            sprint_mode = 1
            sprinting = true
            magload_interrupts = 0
            ui_mcm = { get = function(path)
                if path == "mags_autoload/ma_reports/report_mode" then return 2 end
                return sprint_mode
            end }
            IsMoveState = function(state) return sprinting and state == "mcSprint" end
            RegisterScriptCallback = function() end
            magazines.do_interrupt_magload = function()
                magload_interrupts = magload_interrupts + 1
            end
            mag_field_load = {
                busy_hands_tick = function()
                    if IsMoveState("mcSprint") then
                        magazines.do_interrupt_magload()
                    end
                end
            }
            on_game_start()
            mag_field_load.busy_hands_tick()
            """
        )
        self.assertEqual(self.lua.globals().magload_interrupts, 0)

        self.lua.execute(
            """
            sprint_mode = 0
            mag_field_load.busy_hands_tick()
            """
        )
        self.assertEqual(self.lua.globals().magload_interrupts, 1)

        self.lua.execute(
            """
            sprint_mode = 1
            magazines.do_interrupt_magload()
            """
        )
        self.assertEqual(self.lua.globals().magload_interrupts, 2)

    def test_aml_unload_all_waits_for_driver_then_finishes(self):
        spare_mag = self.lua.globals().make_test_mag(
            2, "test_mag", self.lua.table_from(["fmj", "fmj"])
        )
        self.lua.execute(
            """
            test_driver = { is_animating = function() return false end }
            magazine_action_active = false
            magazines.SEAM_CONTRACT = "test"
            magazines.get_load_driver = function() return test_driver end
            magazines.begin_mag_load = function() end
            magazines.action_in_progress = function() return magazine_action_active end
            magazines.action_start_magload = function() magazine_action_active = true end
            magazines.begin_round_loop = function(mag)
                magazine_binder.get_data(mag:id()).loaded = {}
                magazine_action_active = false
            end
            magazines.get_mag_time = function() return 0.1 end
            magazines_aml = {
                CONTRACT = "test",
                get_driver = function() return test_driver end,
                set_speed = function() end
            }
            magazines_mcm = { get_config = function(key)
                if key == "load_behavior" then return 0 end
            end }
            magazine_binder.is_carried_mag = function() return false end
            """
        )

        self.api.start_unload_all()
        self.assertTrue(self.api.queue_active())

        self.lua.globals().set_clock(100)
        self.api.on_update()
        self.assertTrue(self.api.queue_active())

        self.lua.globals().set_clock(200)
        self.api.on_update()

        self.assertEqual(len(spare_mag["data"]["loaded"]), 0)
        self.assertFalse(self.api.queue_active())


if __name__ == "__main__":
    unittest.main()
