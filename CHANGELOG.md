# Changelog

## Unreleased

## v0.4.0-rc.4

- Custom spinner (used with the original Mags Reloaded host) now supports
  click-to-cancel like the Priler fork: manual loading and unloading show the
  spinner on the magazine, hovering the magazine shows a cancel X and turns the
  spinner red, and a left click cancels the action. The Mags Reloaded
  `Cancel on click` option is respected when it exists.

- Added a FOMOD installer. Page 1 chooses the compatible magazine mod: Mags
  Reloaded by Priler (default), Mags Reloaded (original by Andtheherois), or
  Mags Redux (placeholder option; compatibility is not implemented yet). Page 2
  chooses the spinner: Original Spinner by Priler (default for Priler), Custom
  Spinner, or No spinner (available for every host).
- Custom spinner files now live in a separate installer payload, so the Priler
  spinner option keeps Priler's own files. No spinner installs a stub
  `mag_load_spinner.script` that disables the spinner on every host.
- MCM text now states clearly that field mode (loading and unloading without
  opening the inventory) works with or without AML. README updated the same way.
- FOMOD descriptions now list the links to both Mags Reloaded versions (Priler
  fork and Andtheherois original) and the recommended or optional mods, with a
  short explanation of which host to install and what each extra mod does.

## v0.4.0-rc.3

- Added compatibility with the original GAMMA Mags Reloaded 1.05 by
  Andtheherois. The mod now provides the AML driver seam, single-round
  loading/unloading helpers and missing MCM key fallbacks at runtime, so
  Animated Magazine Loading works without the Priler fork and without editing
  the original mod files. The old "AML detected, host API unavailable"
  notification is gone.
- Reworked the loading spinner to follow the Priler fork approach (XML static
  widgets and atlas texture frames). While magazines are loaded or unloaded, a
  spinner and a fill gauge appear on the active magazine icon, and a spinner
  with a live `loaded / capacity` round counter appears in the middle of the
  screen when the inventory is closed. Clicking cancels as before.
- The spinner and gauge use our own textures: a rotating amber radiation
  trefoil and a matching amber progress ring. The counter text color matches
  the spinner. The spinner and gauge no longer depend on Priler's textures
  being enabled.
- Fixed the spinner not showing and the Priler spinner disappearing when both
  mods were installed. Our `mag_load_spinner.script` uses the same file path
  and intentionally overrides Priler's file, so it keeps Priler's behavior
  (spinner, gauge, click cancel) and adds the live counter.
- Added built-in magazine marks (FMJ / AP / HP; Buckshot / Slug / AP for
  shotguns) for the original GAMMA Mags Reloaded. The first inventory
  right-click entry opens the mark list; the mark is stored in the magazine
  data and read by Autoload. A marked magazine shows a colored label (for
  example `FMJ`) on its inventory icon and a colored "Marked as" line in its
  tooltip. The menu is skipped when the Priler fork already provides marks.
- Added an MCM *On-screen reports* option: Off (default), Important only
  (final ammo state), or Full. Removed the unneeded AML loading-start message.
- Fixed the queue stopping after the inventory is closed when *Continue the
  queue after closing inventory* is on: the original host's inventory-key
  cancel no longer ends the queue.
- Fixed a Lua crash (`bad argument #1 to 'tonumber'`) when the AML MCM speed
  keys are not present in the active Mags Reloaded MCM.
- Added the separate active weapon magazine refill key (default K) that refills
  the equipped weapon's magazine; the existing Autoload key (B) is unchanged.
  Optional Immersive Ammo Check integration is available in MCM. Empty unmarked
  magazines are skipped, and marked-ammo conflicts respect the existing MCM
  setting.
- The sprint continuation setting now also applies to manual AML magazine unloading.

## v0.3.0-rc.1 (optional pre-release)

- Refactored balancing and queue logic without intended gameplay changes.
- Added LuaJIT characterization tests for balancing, autoload, AML, cancellation, and input handling.
- This pre-release is intended for optional testing and is not a stable release.

## v0.27

- Improved the MCM layout with dedicated tabs and restored localized option names and descriptions.

## v0.26.1-test

- MCM options are now organized into Autoload, Balancing, Unloading, AML / Field mode, and Reports & diagnostics tabs. Existing settings remain readable after the layout change.
- Field mode: the key combination is now fully configurable in MCM
  (*Key combination outside the inventory*): **Key alone**, **Alt / Ctrl / Shift + key**,
  or **Custom key + key** with your own key (*Custom combination key*).
- With *Key alone* the key press is **not** blocked, so it still does its normal job in the
  game (for example C = crouch); with a combination the press is consumed. The descriptions
  explain this, so pick keys nothing else uses when running without a combination.
- Clearer names and descriptions for all field-mode options (EN/PL). The Autoload key is no
  longer labelled "(in inventory)", since it also works outside it with field mode on.

## v0.26.0-test

- New optional mode: start autoload, balancing and unloading **without opening the
  inventory** (MCM: *Run without opening the inventory*, off by default). Needs AML and
  *Continue queue after closing inventory*.
- Outside the inventory the usual keys need a modifier held (MCM: *Modifier key*,
  default Alt; Ctrl, Shift or None are available) because keys such as C (crouch) mean
  something else in the game. The key press is consumed so it does not also crouch.
- It does not start while sprinting (unless sprint is set to "continue"), while another
  magazine action is running ("hands are busy"), when you are dead, or when another
  window (PDA, dialog, menu) has the input. Pressing the key again cancels the queue.
- A queue started this way has no inventory-close delay or grace window.
- MCM descriptions now mention that the fire button interrupts too.

## v0.25.2-test

- The fire button now also interrupts loading, unloading and balancing (field mode,
  inventory closed). The last weapon is then drawn automatically: if the game has not
  drawn it within ~250 ms, the mod activates the slot that was in hand before the queue
  hid it. Choosing a weapon yourself (keys 1-6, next/prev) cancels this.
- Weapon-slot keys (`kWPN_1`..`kWPN_6`, next/prev) were already interrupt keys; they are
  covered by tests now.
- With `debug` on, every key press during a queue is logged (`klawisz podczas kolejki:
  key=... bind=...`), so the binding names can be verified in-game.

## v0.25.1-test

- New MCM option *Pause between magazines while balancing* (`step_gap`, default 0 ms,
  was a hard-coded 100 ms). Normal autoload already starts the next magazine with no
  gap; balancing waited 100 ms between sessions, which is the suspected cause of the
  weapon being drawn and holstered between magazines. Raise it if 0 misbehaves.
- With `debug` on, every change of action / AML animation / active slot / active
  weapon / inventory mode is logged as `trace t=... action=... anim=... slot=... item=...`
  so a log shows exactly when the weapon is holstered and drawn.

## v0.25.0-test (based on v0.24.3)

### Fixed - queue cancelled when closing inventory (AML field loading)
- The `busy_hands_tick` hook no longer kills the whole queue on any ended action.
  Within a configurable window after closing inventory (MCM: *Inventory-close
  grace period*, default 2000 ms) an interruption that is not a player command is
  treated as temporary: the current magazine is resumed (up to 6 tries), partial
  progress is kept (autoload, unload, balance load/unload).
- New AML actions are not started for ~700 ms after closing inventory, so they do
  not collide with the backpack animation.
- A refused `begin_mag_load` (hands busy) is retried (up to 6x, 300 ms apart)
  instead of aborting the queue with "AML made no progress".
- `continue_field` now defaults to ON (it only has effect when AML is active). It
  used to be decided at MCM build time, which could yield OFF if AML was not yet
  registered, cancelling every queue on inventory close.

### Changed - interruption is player-command only
- Cancels the queue: jump, weapon slots/next/prev, medkit/bandage/quick-use keys
  (`on_before_key_press`), any consumed item (`actor_on_item_use`, magazines and
  ammo ignored), and sprint (when set to "cancel"). Taking damage does NOT cancel.
- An interruption outside the grace window that is not one of the above is still
  treated as "another action" and stops the queue.

### Fixed - balancing churn (weapon drawn/holstered between magazines)
- `distribute_evenly`: the +1 remainder now goes to the magazines that already hold
  the most rounds. Previously 29/30 could be "balanced" into 30/29 by unloading one
  round and loading one round (two animated sessions for nothing).
- Load plan takes as many rounds of one ammo type as possible before switching
  type (mix mode), so one magazine no longer needs many alternating 1-round AML
  sessions. Result also matches the "dominant type first" description.

### Other
- AML speed multiplier now also applies to unload speed.
- Polish MCM text: removed the raw non-ASCII character and the garbled sentence in
  the balance-mix description (file declares windows-1250).
- Queue state and key state are reset in `on_game_start`.
- New MCM option and strings (eng/pol): `close_grace`.
