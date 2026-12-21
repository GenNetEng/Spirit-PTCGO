# Creating a new play format: server, client, or both?

- Date: 2026-12-21. Evidence: Spirit source (read), client strings and `LocalizationDB`, and (added 2026-12-21) a decompile of `pie-src.dll`/`core.dll`; nothing run. Companion: `ptcgo-client-bundle.md`.
- Update 2026-12-21: formats that change **rules** (deck size, copy limits, prize limits: Doduo, Buddy Battle, GLC variants) are covered in `sparklab-formats-feasibility.md`. They are server code changes; this note only covers card-pool formats.
- Short answer: **server-only** if the new format reuses one of the client's built-in format identities; **server plus client patch** if it must appear as its own named format in the client UI. The second case is not proven either way, see 4.

## 1. How formats work today (server)

- Source of truth: `spirit/database/json_data/formats.json`, loaded by `FormatManager` (`spirit/game/decks/formats.py`). Auto-written with defaults on first run. Reload without restart via the admin dashboard "play formats" tab, `GET/POST /admin/api/formats` (`admin_api.py:368`), which validates, writes the file, reloads, re-derives set `legalFormats` and drops cached legality payloads.
- Entry fields (`spirit/game/models/formats.py`): `key`, `guid`, `formatName`, `sets` (set codes), `allSets`, `bannedCards`, `extraLegalCards` (archetype GUID or `SET/number`), `legalFrom` (set code to epoch ms; time-gated legality).
- Legality rule order (`is_card_eventually_legal`): Theme uses the theme-deck registry; basic energy is always legal; banned beats extra-legal beats set membership.
- Where it surfaces to the client:
  - Deck save/validate: `DeckValidator.validate(play_format_guids())` returns per-format rows; names of passing formats go into deck attr `10860` (`data_sync.py:789`). Failure text rides as English strings in loc-key slots.
  - Sets list: each set's `legalFormats` = GUIDs of formats allowing it (`data_sync.py:136`).
  - Archetype legality: `formatLegality` / `formatLegalityTime` arrays, **fixed 4 slots** (`data_sync.py:1006`).
  - Matchmaking: client sends a queue name; `resolve_format_guid` matches GUID, `key`, or `formatName` (`session/manager.py:115`).
  - Tournaments: format must be in a hardcoded tuple `("Unlimited","ThemeDeck","Modified","Expanded","Legacy")` (`tournaments/manager.py:58`).
  - `GET_ALL_BANNED_CARDS_BY_FORMATS` always returns `{}` (`data_sync.py:361`): bans are enforced at deck validation only; the client banned-card screen stays empty.

## 2. Case A: change what an existing format means (server only)

Edit `formats.json` (or the dashboard): add or remove sets, ban or allow cards, schedule sets with `legalFrom`. Keep the built-in `guid` and `formatName` (`Modified`, `Expanded`, `Legacy`, `Unlimited`, `ThemeDeck`). Players see the same buttons and badges with new rules. Example: a "Standard" limited to `SWSH9`-`SWSH12` plus a ban list. No client patch, no launcher change. This is the recommended route for a custom ruleset; the `key` can be renamed freely (it is server-side only) but the label players see comes from the client's own strings.

Limits: you cannot have two live formats with the same wire identity, and the visible name ("Standard", "Expanded") is a client localization string.

## 3. Case B: a brand-new named format (likely both)

Server work (small): new entry in `formats.json` with a fresh GUID and `formatName`. Done by the dashboard. Also extend the tournament tuple if it should be tournament-playable.

Client facts that make server-only unlikely (verified by string search, see `ptcgo-client-bundle.md` section 4):

- The client embeds the six GUIDs and the names `Modified`/`Expanded`/`Legacy`/`TrainerChallenge` as literals, plus one hardcoded `*LegalMonitor` class per format.
- Format display text, icons and play-screen entries are per-format localization keys and Unity assets (`pregame.ui.playformat.*`, `common.format.*`, `deckvalidationpopup.infotext.*`). A new format has no string, no icon, no button.
- `FormatLegalityProvider` has 4 slots; a fifth format has no slot, so its card legality would not reach the deck builder.

So a new format needs a patch to `pie-src.dll` (format list, legality slot, monitor) and likely new/edited Unity assets and `LocalizationDB` rows. The patch route already exists: the server operator's `mac-repair.zip` replaces `pie-src.dll`, `core.dll`, `FreeTypeInterop.dll`, the executable and `CodeResources`; the launcher verifies, consents and swaps it (see `client-patching-for-windows-launchers.md`). A new-format patch would be a new version of that zip. Cost: whoever builds `pie-src.dll` needs the source or a decompile-edit-recompile toolchain; macOS needs ad-hoc re-signing; Windows needs its own patch (the launcher's Windows story is unverified).

## 3b. Decompile result (2026-12-21)

The decompile confirms Case B needs a client patch, and refines it (details in `ptcgo-client-bundle.md` section 6):
- Format list is code: `K.w.DeckType` enum, a fixed queue dropdown (`VersusQueueTypeDropDown`), and four prefab checkboxes. GUIDs are constants in `F/L.cs`. Nothing is read from the server.
- A server-defined new format is **inert**, not harmful: `DeckValidationManager` ignores unknown format names, so no flag is set and no queue offers it.
- Card legality has 3 client slots (Modified, Expanded, Legacy). A new format cannot get its own card-legality data without a patch; it must share a slot or rely on server deck validation alone.
- **Cheapest viable design without a client patch:** reuse an existing identity (for example the `Legacy` entry, which is in the dropdown) and give it the new ruleset on that server. With a patch: add a `DeckType` value, a dropdown entry, a flag and a loc string; every one is a small, mechanical change in known classes.

- `legalFormats` on sets (traced): used by the client only for card format icons and the collection format filter, never for rules. Unknown format GUIDs there map to `Unlimited` and do nothing (`ptcgo-client-bundle.md` 6a).

## 4. What is not known (do before committing to B)

1. ~~Unknown-format behavior~~ answered by the decompile for the validation path: ignored. The set `legalFormats` path is also traced (icons and filter only, unknown GUID becomes Unlimited).
2. ~~Whether the play screen is data-driven~~ answered: it is not (see 3b).
3. Whether Case A is enough for the real goal. If the goal is "different card pool or bans", it is.
4. A workaround to test: queue name only. Spirit accepts any `key`/`formatName` string as a queue name, so a client that can send a custom name (a patched button) needs no new GUID or slot; legality would then be server-validated only.

## 5. Recommendation

1. Use Case A for any ruleset change. Zero client work.
2. Run the unknown-format experiment (4.1) to learn what B costs.
3. Only then decide on a `pie-src.dll` patch, with a decompile as its own approved step.
