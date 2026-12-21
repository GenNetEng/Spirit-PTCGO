# PTCGO client bundle: what it is and what it can do

- Source: `ptcgo-launcher/app-bundle/macos/` (stock macOS game, build 2.95.0.5815, frozen: the original developer no longer updates it). Date: 2026-12-21.
- Method: file listing, `Info.plist`, `cake.cfg`, the localization DB, and string extraction (UTF-16) from `pie-src.dll` and `core.dll`. Sections 1-5 come from strings and file listings. **Section 6 comes from a decompile** (ILSpy `ilspycmd` 11.3 on `dotnet` 11, `-p` project output, 4,567 C# files, kept outside the repo in a scratch folder; nothing from the decompile is committed). Class and method names are partly obfuscated and every string literal is behind an encrypted-string call (`.MU()`, `.gw()`), so literal values were taken from section 4 evidence or Spirit's code, not from the decompile.
- Companions: `spirit-architecture-and-security.md`, `spirit-http-api.md`, `new-format-creation.md`; launcher side: `ptcgo-launcher/docs/client-patching-for-windows-launchers.md`.

## 1. Layout

| Path (under `Contents/`) | What it is |
|---|---|
| `MacOS/Pokemon Trading Card Game Online` | Unity player stub (28 KB, x86_64). Signed `Developer ID Application: Dire Wolf Digital LLC`. |
| `Frameworks/UnityPlayer.dylib`, `MonoBleedingEdge/`, `libssl/libcrypto.dylib` | Unity runtime, Mono, TLS libs. |
| `Resources/Data/Managed/*.dll` | All game logic, .NET assemblies (see 2). |
| `Resources/Data/{level*,sharedassets*,resources.assets,globalgamemanagers}` | Unity scenes and assets: UI prefabs, icons, textures. |
| `Resources/Data/StreamingAssets/en_US/*.unity3d` | ~230 per-card/per-set art bundles (card art, energy art). |
| `Resources/Data/StreamingAssets/LocalizationDB-UTF8.db` (+UTF16) | SQLite `Lookup(key,value)`: every UI string. |
| `Resources/Data/StreamingAssets/localManifests`, `tcgo-gateway.direwolfdigital.com` | Cached asset manifests, the original gateway host. |
| `Resources/Refresher.app` | Separate updater app. Fetches a manifest and downloads client updates. |
| `Resources/cake.cfg` | Server config: `hostname`, `versionURL`, `assetURL`, 4 `*AppSecret` keys. |
| `Resources/version.txt` | `2.70.0.240` (stale, does not match `Info.plist` 2.95.0.5815). |
| `Plugins/{OSUtils,FreeTypePlugin,Py}.bundle` | Native plugins (OS helpers, fonts, an embedded Python). |

## 2. Managed assemblies

- `pie-src.dll` (3.9 MB): the game proper. Obfuscated type names (`j.U`, `l.x`, `b.X`; Spirit's `constants.py` cites them), but some readable ones survive: `DeckValidationManager`, `FormatLegalityProvider`, `VSPlayDeckFormatController`, `VSPlayTestingDeckFormatController`, `VSPlayScreen`.
- `core.dll` (1.5 MB): shared framework (networking, data model; `DeckFormatID`).
- Support: `pie-core`, `pie-bundles` (asset bundles), `sausage-core`, `core-sqlite`, `protobuf-net`, `ProtobufMessages`/`ProtobufSerializer` (the protobuf messages Spirit mirrors in `spirit/protobuf`), `JsonFx`, `NGUI` (UI toolkit), `P31RestKit` (HTTP), `zxing.unity` (QR codes), `Ionic.Zlib`, `FreeTypeInterop`, Unity modules, mscorlib.

## 3. Capabilities (what the client does, by area)

1. **Boot and update.** Reads `cake.cfg`; asks `versionURL` for config/MOTD and `assetURL` for manifests and card bundles. Play launches the Refresher (`-s 5815#en_US`), which ignores `cake.cfg` and fetches a hardcoded CloudFront URL that is dead. Fixed today by the server operator's patched client (see launcher doc).
2. **Login.** CAS-style HTTP login (`/sso/login`, one-time ticket) then TCP auth. Spirit side: `spirit-architecture-and-security.md` section 5.
3. **Gameplay protocol.** TLS TCP "Warg" protocol: 12-byte header, JSON and protobuf bodies, routed by message name. Client renders; the server is authoritative (Spirit runs the rules).
4. **Collection, decks, deck builder.** Deck builder validates locally AND asks the server (`ValidateDecks` messages). Deck attribute `10860` (`VALID_FORMATS`) lists format names a deck passes; badges and play buttons read it.
5. **Play flow.** `VSPlayScreen` plus format controllers pick a format and send a queue name to matchmaking. Spirit resolves it with `FormatManager().resolve_format_guid`.
6. **Economy and meta.** Store, packs, trades, quests, tournaments, codes, MOTD pages. All server-driven JSON; no client logic needed to add content of an existing kind.
7. **Card content.** Card definitions (stats, attacks text) come from the server; art comes from `StreamingAssets/en_US/*.unity3d` bundles, or from server-supplied asset bundles (Spirit's `re_tools/create_card_bundle.py`, `auto_bundle*`).
8. **Localization.** UI text comes from `LocalizationDB`; unknown keys render verbatim (Spirit relies on this: `validation.py` sends English text as the key).

## 4. Where the client hardcodes game-format knowledge

Verified by string extraction from `pie-src.dll`:

- The six format GUIDs, as literal strings: Standard `6402e830-…`, Expanded `98c83df9-…`, Unlimited `6a1dec5a-…4135`, TrainerChallenge `6a1dec5a-…4136`, Legacy `6b33d420-…`, Theme `1414fd67-…`. Identical to Spirit's `DeckFormat` enum (`spirit/game/attributes.py:396`).
- Wire names: `Modified`, `Expanded`, `Standard`, `TrainerChallenge`; types `ModifiedLegalMonitor`, `ExpandedLegalMonitor`, `LegacyLegalMonitor` (per-format "is this deck legal" watchers); `RandomStandardBooster` / `RandomExpandedBooster` / `RandomLegacyBooster`.
- Spirit's own comment (`spirit/game/models/formats.py:6`): the client hashes these exact strings in `DeckValidationManager.updateValidations`; `Standard` is `Modified` on the wire.
- Per-format UI text keys in `LocalizationDB`: `common.format.{legacy,expanded,unlimited}`, `deckregistration.formats.*`, `deckvalidationpopup.infotext.*deck.typeinformation` ("This icon represents the Expanded format"), `pregame.ui.playformat.*` (modified/unlimited legal and not-legal, challenge text), `deckbuilder.alerts.invalid.modifiedIllegal`. Format icons are Unity assets (not extracted).
- `FormatLegalityProvider` takes 4 fixed slots (Spirit `data_sync.py:1006`: `[Modified, Expanded, Legacy]`, `[3]` unused/Unlimited).

## 5. Open questions before the decompile (answered in section 6 where noted)

- How `VSPlayScreen` builds its format list: fixed buttons (**inferred**) or from server data.
- What the client does with a valid-format name or set `legalFormats` GUID it does not know: ignore, or throw. Spirit already clears `featuredArchetypes` because an unknown value caused a `KeyNotFoundException` (`data_sync.py:131`), so unknown-ID crashes are a real risk here.
- Whether `ModifiedLegalMonitor` etc. enforce rules client-side (blocking the deck builder) independent of the server.

## 6. Decompile findings: how formats and deck rules work in the client

Class paths are inside `pie-src` unless noted. File names are ILSpy output names.

**Format identity is hardcoded in three places.**
1. `F/L.cs`: `DeckValidationTypes` enum (TrainerChallenge, Theme, Modified, Unlimited, All, Expanded, Legacy), the six GUID constants, and `GetValidationIDFor` / `GetValidationTypeForID`. An unknown GUID falls back to **Unlimited**.
2. `K/w.cs`: `DeckType` enum (NONE, Unlimited, Unfinished, Intermediate, Modified, ThemeDeck, TrainerChallengeDeck, Expanded, Legacy). This is the play-screen "scenario" type and it becomes the matchmaking queue name (`VSPlayNowButton.cs:92`: prefix + `DeckType`).
3. `VersusQueueTypeDropDown.populateDropDownDictionary` builds the queue dropdown from fixed code: ThemeDeck, Modified, Expanded, Legacy (plus Unlimited in friend challenges). `VSPlayDeckFormatController` binds four fixed checkboxes (Theme, Modified, Unlimited, Expanded) set in the Unity prefab. **No format list comes from the server.**

**How the server's validation results are used.** `DeckValidationManager.updateValidations` (line 274) stores each `DeckValidationResult` in a dictionary keyed by format GUID, then switches on `FormatName` (hashed) to set one of six flags: Theme, Modified, Unlimited, TrainerChallenge, Avatar, plus Expanded/Legacy. **A result with an unknown format name is stored but sets no flag.** Whether a deck is playable in a queue is `K/G.ValidFor(DeckType, deck)`, which reads only those flags. So a new format name from the server is inert: no crash seen in this code path, no button, nothing playable. (Answers "unknown format behavior": ignored here. Other paths such as the unknown `legalFormats` GUIDs on sets were not traced.)

**Card legality slots.** `pie.code.pie.gameModules/FormatLegalityProvider.cs` reads `FormatLegality[0..2]` and `formatLegalityTime[0..2]` only: Modified, Expanded, Legacy. Anything in slot 3+ is ignored by the client. Matches Spirit's `data_sync.py:1006`.

**Deck rules enforced locally by the client.**
- Deck builder adds (`K/T.cs`): hardcoded 4 copies per name (`> 4` at lines 370-381) and a 60-card ceiling (`> 60`, line 126). Basic energy is exempt through an archetype flag. A 2-copy format is **not** enforced in the builder, a player can add 3-4 and only the server's `MaxDuplicates` result objects.
- Deck status (`CakeDeckExtensions.IsValidAll`, line 130): `num == 60` gates the "complete" and "valid" flags (`E`, `B`, `A`), plus one ACE SPEC and one other limited card, at least one Basic, all cards owned. Used for deck-tile state and import checks (`GridCellNewDeckButtonRenderer.FormatTypeDeckCheck`, line 225, also `num == 60`). A 30-card deck would show as incomplete in the deck list. Whether that blocks Play does not follow from this code: the queue gate is `ValidFor`, which uses server flags, but Modified/Expanded/Legacy also call `AllCardsOwned`.
- Server-sent failure types shown by the client include `ExactSize` (with a localized dialog `deckbuilder.alerts.invalid.decksize`), `MaxDuplicates`, `MustContain`, `UnownedCards`, `MaxXWithAttribute` (ACE SPEC), `MutuallyExclusiveCards`. `ExactSize` text comes from the server's explanation but the dialog uses the client's own loc key.

**Constants:** `N/j.cs:421,439` define `60` twice (likely deck size); `core.dll` has no format logic beyond `DeckFormatID`.


### 6a. Set `legalFormats` (traced 2026-12-21)

- Parsed into the set record (`N/j.cs` class `n.j.K`, `[JsonName("legalFormats")] string[]`).
- Single consumer: `CakeArchetypeExtensions.GetValidFormatsForArchetype` (line 104). Every card starts with `Unlimited`; adds `Theme` if the card is a theme-deck card; then for each GUID in the card's set `legalFormats` adds `F.L.GetValidationTypeForID(guid)`. A set the client does not know, or a card with no set, gets `All`.
- Callers of that function: `FormatRenderer` (the small format icon on cards, priority Theme > Modified > Expanded > Legacy > Unlimited, `All` gives no icon), the collection filter `B/W.cs` (filter by format), and `LargeUnivItemRenderer` (card detail view).
- **Display and filtering only. It does not gate deck building, validation or play.** Real legality comes from server deck-validation results and the 3 legality slots.
- Unknown GUIDs map to `Unlimited` via `GetValidationTypeForID`'s default: harmless, no exception. So a custom format GUID in a set's `legalFormats` shows no icon of its own and nothing breaks.
- Consequence for Spirit: `legalFormats` only affects icons and the format filter. A custom ruleset on an existing slot gets correct icons automatically (`formats.json` already drives it, `data_sync.py:136`).

### 6b. Prize setup (traced 2026-12-21)

- **The client has no prize-count rule.** No constant for the number of prizes at match start or for win checks was found in `core` or `pie-src`. Prizes are entities: the server creates the prize-pile entity with N children and the client renders whatever it holds (`PlaymatUtil.cs:254`, `PrizeCardClickHandler` reads `Children.Count`). The win ("took all prizes") is decided server-side (`game_session.py:2392`).
- Dealing and taking prizes are server-driven animations and prompts (`R/B.cs`, `Q/M.cs`: prize-selection views take the count from the prompt).
- Hardcoded visual assumptions, all cosmetic or layout:
  - `PrizeCardClickHandler.DefaultPrizeCount` (prefab value, serialized; the code special-cases `== 6`) is how many prize cards are shown before the paging buttons appear. More than that pages (so multi-take and large piles work); fewer simply show fewer cards.
  - `PlaymatPlayAudio` starts at 6 prizes per side and switches to "near victory" music at 2 or fewer remaining.
  - The playmat prefab's prize slot layout is a Unity asset, not code. Whether it leaves empty slots at 3 or 4 prizes was not checked.
- Conclusion: a format with a different prize count is **server-only** (`PRIZE_COUNT` in `session/constants.py:39` and `_deal_prizes` at `game_session.py:5482`); expect the right behavior with possible cosmetic oddities (audio, empty slots). Needs a live look at the playmat to confirm.

### 6c. Fixing the cosmetic prize leftovers (effort, 2026-12-21)

Nothing here was changed or run. Order is by how much each matters.

| Leftover | Where | Matters when | Fix | Effort |
|---|---|---|---|---|
| Near-victory music at 2 or fewer prizes | literal `<= 2` in `PlaymatPlayAudio.set_PlayerPrizeCardAmount` and `set_OpponentPrizeCardAmount` (`pie-src.dll`) | formats with fewer than 6 prizes (3 prizes: music after the first prize; 1 or 2: from the start) | Change the literal, or compare against the starting prize count. A few-byte IL patch (Cecil or hex), like the existing 4-byte `core.dll` change. | Small |
| Paging buttons above `DefaultPrizeCount` | prefab default plus `R/B.cs` and `Q/M.cs`, which already set it from the prompt | only when a pile is larger than the default (more than 6 prizes) | None for formats with 6 or fewer prizes. | None |
| Empty prize slots on the playmat | playmat prefab in the Unity data files (`sharedassets*`, `level*`), not code | formats with fewer than 6 prizes, if slots are always drawn | Not yet looked at. Step 1 is to read the prize-slot objects with UnityPy (Spirit already depends on it, `dynamic_pages.py`). If the slots are laid out from the pile (`InitializeSlots` suggests so), nothing to fix. If they are fixed art, edit those assets. | Unknown; largest of the three (data files are about 660 MB, the current patch zip 2.2 MB) |

How a client fix ships: the same path as today's patch. Edit `pie-src.dll`, publish a new zip with the changed files listed in `PATCHDATA.M2H`, the launcher verifies, asks consent and swaps. macOS also needs the executable and `_CodeSignature/CodeResources` re-signed ad hoc. Windows needs its own patch (unverified). Bundle any such fix with other client changes (for example the 60-card deck-tile status) instead of shipping it alone.

Recommended: watch one real match with a 3-prize test setting first. That settles the playmat question for almost no cost.
