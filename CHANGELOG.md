# Changelog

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
