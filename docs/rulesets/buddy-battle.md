# Buddy Battle — Ruleset

> Tagline: one big buddy
> Version: V0.2 · Status: DRAFT · Owner: SparkLab · Last changed: 2026-12-21
> Source of truth for the server rules. If this page and the code disagree, this page is right and the code is a bug.

How to read this page: every rule has an ID. Plain words first. "OPEN" means the owner has not decided yet; do not build an OPEN rule.

## 1. In one paragraph
Buddy Battle is built around one multi-prize Pokémon line (your "buddy") supported by low-cost cards, instead of a full deck of big ex-style Pokémon. The guiding principle: **there must never be a way to have two multi-prize Pokémon in play at the same time.** It is a bridge between casual and competitive play and rewards creative building over expensive cards.

## 2. Quick facts
| Fact | Buddy Battle | Normal Pokémon TCG | Rule ID |
|---|---|---|---|
| Cards in a deck | 60 | 60 | B1 |
| Copies of one card name | 4 (Basic Energy exempt) | 4 | B2 |
| Multi-prize Pokémon allowed | one evolution line only; never two in play at once | no limit | B3 |
| Prize cards | 6 | 6 | none |
| Which cards are allowed | Expanded card pool (Black & White series onward, minus the Expanded ban list) | depends on format | C1 |

## 3. Deck rules
| ID | Rule (plain words) | Legal example | Illegal example | Message shown to the player |
|---|---|---|---|---|
| B1 | Deck size: 60 (same as normal play). | 60 cards | 59 cards | existing size message |
| B2 | Copy limit: 4 per name (normal play). Basic Energy exempt. | 4 copies | 5 copies | existing duplicates message |
| B3 | **The buddy rule.** The deck can never have two multi-prize Pokémon in play at once. A multi-prize Pokémon gives 2 or more prizes (Pokémon ex, V, VSTAR, VMAX, GX, Tag Team, Mega ex, and so on). In practice: all multi-prize Pokémon in the deck are **one evolution line** (the buddy line), the deck has **one card of the buddy's Basic** and **at most one multi-prize card per evolution stage, forming a single chain** (Basic, then Stage 1, then Stage 2; so V plus VMAX **or** VSTAR, never both, because they are two cards at the same stage), and **no non-multi-prize Pokémon in the deck can evolve into a multi-prize card of the line**. | 1 Pikachu V + 1 Pikachu VMAX; 1 Eevee ex + 1 Umbreon ex and no non-ex Eevee | 2 different Pokémon ex; 2 copies of one V; Eevee ex plus a normal Eevee | "Buddy Battle allows one multi-prize evolution line, and no way to have two in play: <names>." |
| B3a | Why: an evolution stacks onto the Basic already in play, so the line is still one Pokémon in play. A second multi-prize Basic, a second copy of the same Basic, or a normal Pokémon that can evolve into a multi-prize card would let a player have two multi-prize Pokémon in play at once. | | | |
| B6 | **Cards that make a Pokémon worth extra prizes count as the buddy.** An Item or Tool that gives its holder extra advantages in exchange for the holder giving more prizes (for example Luxurious Cape: extra HP, but one more prize when it is Knocked Out). **Starting list: Luxurious Cape only** (Q2g); the owner adds more later makes that Pokémon a multi-prize Pokémon. Such a card may be in the deck only if the deck has **no multi-prize Pokémon line**. It uses up the one buddy allowance (the card replaces the buddy rule). At most **1 such card in the whole deck** (all buddy-enabling cards combined). | a deck with Luxurious Cape and no ex or V | Luxurious Cape plus Pokémon ex | "Buddy Battle: <card> counts as your buddy, but this deck already has a multi-prize Pokémon." |
| B4 | At least 1 Basic Pokémon (normal play). | | | existing message |
| B5 | You own every card (normal play on the server). | | | existing message |

## 4. Card pool
- **C1 Allowed cards: the Expanded rules.** Any card from the Black & White series onward, as in the Pokémon TCG Expanded format. Regulation marks do not matter. Rotation does not apply to Buddy Battle.
- **Banned cards:** the official Expanded ban list, copied into `formats.json` (`bannedCards`) and updated by the owner by hand when the official list changes. The server does not fetch it. The list itself still has to be supplied or confirmed when the rules are built.
- **Extra-allowed cards:** none known.
- **Server today:** the `Expanded` entry in `formats.json` lists sets (BW1 and the SWSH sets). It has no ban list, and the sets after SWSH (Scarlet & Violet and newer) and the rest of Black & White are not loaded, so the pool is smaller than real Expanded until more sets are imported.
- **Support cards:** "budget-friendly support" is a goal, not a rule the server can check (no price data). Only limit: buddy-enabling Item and Tool cards (B6). ACE SPEC is allowed as in normal Expanded (1 per deck).

## 5. Rules during a match
No changes: 6 prizes, normal opening hand and mulligan.

## 6. Tricky cases
| Case | Ruling |
|---|---|
| Pokémon V line: V plus VMAX or VSTAR | Allowed. A V is required to evolve into VMAX or VSTAR, so the line stays one Pokémon in play. One V card, plus VMAX or VSTAR, not both (Q2b). |
| **Eevee ex (a Basic Tera ex) line** | Allowed: one Eevee ex and exactly one evolution ex of it (for example Umbreon ex; a second Eeveelution ex is not allowed). **No non-ex Eevee in the deck**: it could evolve into an Eeveelution ex while Eevee ex is also in play. |
| A multi-prize Stage 1 or Stage 2 card evolving from a non-multi-prize Pokémon | Allowed only as the **only** multi-prize card in the deck, and only **1 copy** of it (Q2c). With any other multi-prize card in the deck it is not allowed. |
| Two copies of the same multi-prize Basic | Not allowed (two could be in play). |
| Two different multi-prize Basics | Not allowed. |
| Mega | Counts as multi-prize. |
| A line with multi-prize Basic, Stage 1 and Stage 2 | Allowed: one card per stage in one chain (Q2e). Two different Stage 1 cards of the same Basic are not allowed (a branch), as with the Eevee ex line and V with VMAX or VSTAR. |
| Tag Team (a multi-prize Basic) | One buddy, 1 copy. |
| V-UNION (four pieces that form one Pokémon) | All four pieces together count as one buddy. The deck holds each piece once. |
| One-prize Pokémon with an effect that makes it worth more | Pokémon on their own: the printed card decides (Q7). Exception: the listed buddy-enabling Item and Tool cards count as the buddy (B6). |

## 7. Differences from normal play (summary)
- Multi-prize Pokémon limited to one evolution line, never two in play at once (B3).
- Everything else as normal play (60 cards, 4 copies, 6 prizes).

## 8. How the server builds this (for developers)
| Item | Value |
|---|---|
| Format `key` | `BuddyBattle` |
| Client format slot | the **Standard (`Modified`) button**. Deployment: one server per ruleset; the server's `Standard` format entry in `formats.json` carries this ruleset, as the GLC community server does. Players choose the server in the launcher. No client patch. |
| `formats.json` fields used | `sets` (or `allSets`), `bannedCards` (the Expanded ban list), `extraLegalCards` |
| New rule field | a `buddyRule` check (issue #6, builds on #5): use `EVOLUTION_LOGIC_NAME` and `EVOLUTION_LOGIC_FROM` (`legal_actions.py:475`) to build the evolution graph of the deck, then verify that two multi-prize Pokémon can never be in play together |
| Buddy-enabling cards (B6) | a hand-written list in the format (`buddyEnablerCards`), because the server has no flag for "gives extra prizes". The engine already supports extra prizes on knockout (`modify_prizes_for_knockout`, `game_session.py:2201`), so the match behavior of such cards is covered where the card is scripted |
| Multi-prize detection | `prize_value()` and `has_rule_box()` in `spirit/game/content/definitions.py`; gap: modern "ex", Tera and Mega ex subtypes are not in the server list and the Scarlet & Violet sets are not loaded |
| Failure type | B3 `MustNotContain` (list the offenders) |
| Client side effects (known) | none; the client has no multi-prize check |

## 9. Test decks
| Test | Deck description | Expected result | Rule |
|---|---|---|---|
| T1 | one Pikachu V and one Pikachu VMAX, rest normal | PASS | B3 |
| T2 | no multi-prize Pokémon | PASS | B3 |
| T3 | two different Pokémon ex | FAIL (both listed) | B3 |
| T4 | two copies of the same V | FAIL | B3 |
| T1b | one Pikachu V, one Pikachu VMAX and one Pikachu VSTAR | FAIL (Q2b) | B3 |
| T1c | multi-prize Basic, Stage 1 and Stage 2 of one line, one card each | PASS | B3 |
| T1d | multi-prize Basic with two different multi-prize Stage 1 cards | FAIL | B3 |
| T5 | one Eevee ex plus one Umbreon ex, no non-ex Eevee | PASS | B3 |
| T5b | one Eevee ex plus Umbreon ex plus a non-ex Eevee | FAIL | B3 |
| T5c | one Eevee ex plus two different Eeveelution ex | FAIL (Q2d) | B3 |
| T4b | two copies of the buddy Basic (Eevee ex x2) | FAIL | B3 |
| T7 | Luxurious Cape and no multi-prize Pokémon | PASS | B6 |
| T7b | Luxurious Cape and a Pokémon ex | FAIL | B6 |
| T7c | two copies of Luxurious Cape | FAIL (Q2f) | B6 |
| T6 | V-UNION with four pieces | PASS as one buddy (per Q3) | B3 |

## 10. Open questions
| # | Question | Owner's answer | Date |
|---|---|---|---|
| Q1 | Deck size, copies and prizes: normal (60 / 4 / 6)? | Yes, all normal | 2026-12-21 |
| Q2 | What does "one multi-prize Pokémon" mean? | One evolution line; never two multi-prize Pokémon in play at once. The Eevee ex line: one Eevee ex plus one evolution ex, no non-ex Eevee. Same principle for V with VMAX or VSTAR (a V is required) | 2026-12-21 |
| Q2a | Is the buddy Basic limited to 1 copy (from the "never two in play" principle)? | Yes, exactly 1 copy of the buddy Basic | 2026-12-21 |
| Q2d | May a deck hold two different Eeveelution ex with the one Eevee ex? (The owner earlier said "one evolution EV EX".) | No: exactly one Eeveelution ex with the one Eevee ex | 2026-12-21 |
| Q2b | May a V line have both a VMAX and a VSTAR (one V)? | No: only one of VMAX or VSTAR | 2026-12-21 |
| Q2e | Does "one Basic plus at most one evolution" also cover lines with a multi-prize Stage 1 and Stage 2 (two evolutions)? | No: the whole chain is allowed, one card per stage, no two cards at the same stage (no branches) | 2026-12-21 |
| Q2c | May the buddy be a Stage 1 or Stage 2 multi-prize card evolving from a non-multi-prize Basic, when it is the only multi-prize card? | Yes, allowed. Exactly 1 copy of that card (two copies could both be in play) | 2026-12-21 |
| Q2f | How many copies of a buddy-enabling card (Luxurious Cape and similar)? | 1 copy in total, all buddy-enabling cards combined | 2026-12-21 |
| Q2g | Which cards are on the buddy-enabling list? The server has no data flag for "gives extra prize", so the list is hand-written. | Start with Luxurious Cape only; the owner adds cards later by editing the list (no code change) | 2026-12-21 |
| Q3 | Tag Team and V-UNION: how do they count? | Each counts as one buddy | 2026-12-21 |
| Q4 | Which cards are legal (by regulation mark, set, or all)? | The Expanded rules | 2026-12-21 |
| Q5 | Any banned or extra-allowed cards? | Copy the official Expanded ban list; the owner updates it | 2026-12-21 |
| Q6 | Any limits on support card types? | Yes: Items and Tools that make the holder worth extra prizes count as the buddy (B6) | 2026-12-21 |
| Q7 | Printed prize value, or effective value? | Printed card for Pokémon; the listed buddy-enabling Item and Tool cards are the exception (B6) | 2026-12-21 |
| Q8 | Does the buddy line count once or per stage? | Once: the whole line is one buddy | 2026-12-21 |

## 11. Change log
| Date | Version | Change |
|---|---|---|
| 2026-12-21 | V0.1 | First draft; proposals marked, gaps OPEN |
| 2026-12-21 | V0.2 | Q2 answered: one evolution line, never two multi-prize in play; Eevee ex exception |
| 2026-12-21 | V0.3 | Q2a answered: exactly 1 copy of the buddy Basic |
| 2026-12-21 | V0.4 | Q2d answered: Eevee ex line has exactly one Eeveelution ex |
| 2026-12-21 | V0.5 | Q2b answered: V line has one V plus VMAX or VSTAR, not both; rule generalized to one Basic plus at most one evolution |
| 2026-12-21 | V0.6 | Q2c answered: a multi-prize evolution of a normal Pokémon is allowed as the only multi-prize card, 1 copy |
| 2026-12-21 | V0.7 | Q1 answered: 60 cards, 4 copies, 6 prizes |
| 2026-12-21 | V0.8 | Q4 answered: card pool follows the Expanded rules |
| 2026-12-21 | V0.9 | Q5 answered: official Expanded ban list copied, owner maintains |
| 2026-12-21 | V0.10 | Q6 answered: buddy-enabling Items and Tools count as the buddy (B6) |
| 2026-12-21 | V0.11 | Q2f answered: 1 buddy-enabling card in the whole deck |
| 2026-12-21 | V0.12 | Q3 answered: Tag Team and V-UNION each count as one buddy |
| 2026-12-21 | V0.13 | Q2e answered: the whole chain allowed, one card per stage, no branches |
| 2026-12-21 | V0.14 | Format slot decided: Standard button, one server per ruleset |
| 2026-12-21 | V0.15 | Q2g answered: buddy-enabling list starts with Luxurious Cape |
