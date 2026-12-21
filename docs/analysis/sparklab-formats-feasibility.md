# SparkLab formats (LTP, Doduo, Buddy Battle) and GLC pre-evolution rule: what each needs

- Date: 2026-12-21. Source of format specs: `ptcgo-launcher/docs/reference/LabSpark/formats/` (brand manifesto plus one README per format; they are short and leave several rules undefined, see "Open rules"). Evidence on the server side: Spirit source read, nothing run. Client side: strings and localization only, no decompile. Companions: `new-format-creation.md`, `ptcgo-client-bundle.md`.
- Key correction to `new-format-creation.md`: that note treated a "format" as a card pool (which sets and cards are legal). These formats change **rules**: deck size, copy limit, prize value limits. `formats.json` cannot express those today.

## 1. What the server can and cannot express today

| Rule type | Where it lives | Per-format today? |
|---|---|---|
| Legal sets, banned cards, extra-legal cards, set start dates | `formats.json` (`FormatManager`) | Yes |
| Deck size 60 | `DECK_SIZE` module constant, `spirit/game/decks/validation.py:10`, checked in `_base_failures` (all formats) | **No**, global |
| Max 4 copies by name | `MAX_COPIES`, `validation.py:11` | **No**, global |
| At least 1 Basic Pokemon | `_base_failures` | No, global |
| Prizes dealt: 6 | `PRIZE_COUNT`, `session/constants.py:39`, dealt at `game_session.py:5490` | **No**, global, not format-aware |
| Prize value of a Pokemon (1, 2, 3) | `prize_value(archetype_id)`, `game_session.py:2199` | Readable from card data; usable in validation |
| GLC rules (singleton, one type, no rule box, no ACE SPEC) | **Not in this repo** (grep for gym/glc/singleton finds nothing). `docs/servers/glc.md` says the GLC server enforces them. The GLC server is a fork of Spirit. | n/a |

So all four items below are **server-side**, and three of them need a code change (not only data) to make validation rules per-format.

## 2. Per format

### Doduo (30 cards, max 2 copies per name, single-prize Pokemon only)
- Server: add per-format fields to `GameFormat` (`deckSize`, `maxCopies`, `maxPrizeValue`), thread the format into `_base_failures` (it is currently format-independent, so the size and copy checks must move into the per-format loop in `validate`). `maxPrizeValue = 1` is checkable from card data via `prize_value`. Small, contained change plus tests.
- Prize count (client traced, 2026-12-21): the client has no prize-count rule; it renders the prize pile the server creates, and the server decides the win. Changing the count is server-only (`PRIZE_COUNT`, `_deal_prizes`). Cosmetic leftovers: near-victory music at 2 prizes, a prefab default of 6 for paging, and possibly empty slot art. Match start: `PRIZE_COUNT = 6` with a 30-card deck leaves 30 - 7 hand - 6 prizes = 17 in the deck. Playable, but **the spec does not say how many prizes Doduo uses**. If it is not 6, the session must know its format (it is chosen from the matchmaking queue name, `session/manager.py:115`) and `_deal_prizes` must take a count.
- Client (decompiled, 2026-12-21): the deck builder allows any size up to 60 and never forces 60, so a 30-card deck can be built and saved. The client's own deck-status check treats only 60 cards as complete (`CakeDeckExtensions.IsValidAll`, `GridCellNewDeckButtonRenderer`), so the deck tile would show as incomplete, and the "make legal" prompts may appear. Play eligibility uses the server's per-format flags (`K/G.ValidFor`), so it should still work. The 4-copy ceiling is hardcoded; a 2-copy limit is only enforced by the server, with an error shown after the fact.
- Verdict: **server code change; client works but looks wrong** (deck tile status, no live copy cap). A client patch to `IsValidAll` and the add-card cap would clean it up. Live test still needed for the Play button.

### Buddy Battle (one multi-prize Pokemon instead of a full ex engine)
- Pure deck-construction rule: at most N cards with prize value above 1. Server change in validation only (same new per-format rule block, e.g. `maxMultiPrizeCards`).
- **Spec gap:** "one multi-prize Pokemon" can mean one card, or one named Pokemon (up to the copy limit). Needs a decision. Tag/Mega/V-UNION edge cases follow from it (V-UNION counts per piece in `_copy_limit_key`).
- Verdict: **server only** (needs the rule written down).

### LTP (complete decks under $5 from Mega Evolution bulk)
- It is a curated decklist program, not a rule. Price is not game data, so it is not enforceable by validation; enforce by publishing approved lists, or by a fixed `extraLegalCards` allowlist in a format.
- **Content gap:** the loaded sets are BW1, SWSH1-12, CEL25, PGO, CZ, CUSTOM, Free_Energy. There is **no Mega Evolution set**. Making LTP playable means importing those cards (`spirit/tools/import_set.py`, scripts under `scripts/cards/<SET>/`, art bundles) and implementing Mega mechanics in the engine if they differ from ex. That is a large server content task, not a format task.
- Verdict: **server only, but blocked on card content.**

### Format identity (applies to all three)
New names (Doduo, Buddy Battle) have no client button, icon or string; the client only knows its built-in format names (see `new-format-creation.md` section 3). Decompile confirms the client has a fixed format list (see `ptcgo-client-bundle.md` section 6): only Standard(Modified), Expanded, Legacy, Theme, and Unlimited in friend challenges can be queued. Practical routes without a client patch:
1. One ruleset per server: the community server maps its ruleset onto a built-in slot (e.g. the "Standard"/`Modified` button or `Legacy`). GLC already works this way: players pick a server profile in the launcher, and the server decides what "legal" means.
2. Run several formats on one server by reusing different built-in slots (Standard, Expanded, Legacy, Unlimited), with labels players must learn. Awkward UX.
3. Client patch for named buttons and icons: only if the product needs real "Doduo" and "Buddy Battle" labels.

## 3. GLC update: off-type pre-evolution for lines without one

Stated rule (user, 2026-12-21): Pokemon that have no evolution line may take an off-type pre-evolution if none exists. Example: Eevee and the Eeveelutions. **My reading, please confirm:** in GLC a deck is one type, so Jolteon (Lightning) needs Eevee (Colorless) on the Bench to evolve; the update would let an off-type Basic into a one-type deck when it is the only possible pre-evolution of a Pokemon in that deck. If the intent differs (for example lines with no pre-evolution at all gaining a made-up one), the design below changes.

Server feasibility:
- Evolution in-game is **name-based, not type-based**: `legal_actions.py:475-481` matches the evolution's `EVOLUTION_LOGIC_FROM` string against the target's `EVOLUTION_LOGIC_NAME`. An off-type Eevee evolves into Jolteon in a match with no engine change.
- So the change is in **deck validation** (the GLC one-type check, which lives in the GLC fork, not in this repo). Rule shape: a Basic Pokemon of another type is allowed if some card in the deck has `EVOLUTION_LOGIC_FROM` equal to its logic name and matches the deck type, and no same-type card exists in the pool that could fill that pre-evolution slot. The "no same-type pre-evolution exists" test is computed from loaded card data (`evolves_from_chain`, `definitions.py:85`). Both attributes are card data the server already holds.
- If instead new cards are created (a custom off-type pre-evolution), that is the existing custom-card path (`CUSTOM` set, `README.md:104`), data plus a script, server only.
- Client (decompiled): the deck builder does not check type or evolution lines, only the 4-copy name cap, ACE SPEC limits, and Basic-present. It displays server results. **Server-only.** Live test still needed.
- Where it belongs: the GLC fork's validator. If GLC rules are to live in upstream Spirit, they first need porting in as a per-format rule set (same mechanism as Doduo).

## 4. Common implementation, proposed

One change unlocks Doduo, Buddy Battle and GLC rules: extend `GameFormat` with optional rule fields (`deckSize`, `maxCopies`, `maxPrizeValue`, `maxMultiPrizeCards`, `singleton`, `oneType`, and so on), default to current behavior, validate them in the dashboard payload, and apply them in `DeckValidator.validate` per format. Bans, sets and dates keep working unchanged. Prize count per format is a second, separate change in session setup.

## 5. Open rules to settle with the format owner

- Doduo: prize count; does the 2-copy limit apply to basic energy (Spirit exempts basic energy); are all trainer types legal.
- Buddy Battle: one card, or one named Pokemon; does it count Mega, Tag Team and V-UNION.
- LTP: the exact approved list or the card pool; who verifies the $5 cap.
- GLC pre-evolution: confirm the reading above, and whether it covers only Eevee-style fan-out lines or any Pokemon whose pre-evolution is off-type.
