# Doduo — Ruleset

> Tagline: Basic · Fast · Two Copies
> Version: V0.1 (from SparkLab Doduo V1.0, 2026) · Status: DRAFT · Owner: SparkLab · Last changed: 2026-12-21
> Source of truth for the server rules. If this page and the code disagree, this page is right and the code is a bug.

How to read this page: every rule has an ID. Plain words first. "OPEN" means the owner has not decided yet; do not build an OPEN rule.

## 1. In one paragraph
Doduo is a fast, low-cost format for new players, youth events, and anyone who wants quick games. Decks are half size (30 cards) and you may use at most 2 copies of any card by name. Only one-prize Pokémon are allowed, so there are no big multi-prize Pokémon to chase. The name comes from the two-headed Doduo: two copies.

## 2. Quick facts
| Fact | Doduo | Normal Pokémon TCG | Rule ID |
|---|---|---|---|
| Cards in a deck | 30 | 60 | D1 |
| Copies of one card name | 2 | 4 | D2 |
| Prize cards each player sets aside | 3 | 6 | P1 |
| Opening hand | 7 (unchanged) | 7 | P2 |
| Bench size | 5 (unchanged) | 5 | none |
| Card types not allowed | Pokémon with a rule box (ex, V, ...); Pokémon worth more than 1 prize; ACE SPEC cards | none (1 ACE SPEC allowed in Standard) | D3, D7, D8 |
| Which cards are allowed | by regulation mark: F, G, H, I, J ("Standard + 2") | Standard: current marks only | C1 |
| Suggested time limit (event guidance, not enforced by the server) | 15 min for best of 1; 30 min for best of 3 | 50 min, best of 3 | E1 |

## 3. Deck rules
A deck is legal only if **every** rule below passes.

| ID | Rule (plain words) | Legal example | Illegal example | Message shown to the player |
|---|---|---|---|---|
| D1 | The deck has exactly 30 cards. | 30 cards | 29 or 31 cards, or a normal 60-card deck | "A Doduo deck must contain exactly 30 cards (this deck has N)." |
| D2 | No more than 2 cards with the same name. Cards with the same name but different artwork or set count together. | 2 Pikachu, any art | 3 Pikachu | "A Doduo deck can't contain more than 2 cards with the same name: <names>." |
| D2a | Basic Energy is exempt from D2 (same as normal play). Decided (Q3). | 12 Basic Lightning Energy | not applicable | none |
| D3 | Every Pokémon in the deck is a one-prize Pokémon. A Pokémon that gives 2 or more prizes when knocked out is not allowed. | Pikachu, Eevee | any Pokémon ex, V, VMAX, GX, Tag Team (if they give 2+ prizes) | "Doduo allows only one-prize Pokémon: <names>." |
| D4 | The deck has at least 1 Basic Pokémon (same as normal play). | 1+ Basic Pokémon | no Basic Pokémon | existing message |
| D5 | You own every card in the deck (same as normal play on the server). | all owned | an unowned card | existing message |
| D6 | Every card is legal under C1: it has a legal regulation mark (F, G, H, I, J), or it is Basic Energy, or another printing of the same card has a legal mark. The mark is the small letter at the bottom of the card. | a card marked G; an old-mark Ultra Ball when a legal-mark Ultra Ball exists | a card marked E with no newer printing | "Doduo allows only cards with regulation marks F, G, H, I, J: <names>." |
| D7 | No ACE SPEC cards. | none | any ACE SPEC Trainer or Energy | "Doduo does not allow ACE SPEC cards: <names>." |
| D8 | No Pokémon with a rule box (for example Pokémon ex, V, VSTAR, VMAX, GX, EX, Tag Team, Mega ex). Radiant Pokémon are included (Q10). This also removes every multi-prize Pokémon, so D3 is a safety net for cards the rule-box list misses. | any Pokémon with no rule box | Pokémon ex, Pokémon V | "Doduo does not allow Pokémon with a rule box: <names>." |

## 4. Card pool (which cards may be used)
- **C1 Legal cards are chosen by regulation mark, not by set.** Doduo is "Standard + 2": it uses the same rule as the Standard format, plus the two marks just before it, G and F. Today Standard uses H, I, J, so Doduo uses **F, G, H, I, J**.
- **Rotation:** Doduo rotates at the **same time as Standard**. The date of the next rotation is not known yet. When it happens, the oldest marks leave the list (F first, then G), as in Standard. Until then the list stays F-J.
- **Cards with no mark (decided, Q4a):** Basic Energy is always legal. Any other card with no mark (or with an old mark) is **legal if another printing of the same card has a legal mark**, as in real Standard (think Super Rod or Ultra Ball: an old printing is legal because a newer one is). Otherwise it is illegal, unless it is on the extra-allowed list.
- **What "the same card" means (decided, Q4c):** two printings are the same card only if (1) the names are identical and (2) all text on the newer card is functionally identical to the older card. This is the Play! Pokémon Tournament Handbook rule 4.1.3 (Reprinted Cards in the Standard & Expanded Formats). Pokémon are rarely reprinted unchanged, so this mostly decides Trainer cards.
  - Functionally identical means the same effect even if the wording differs. Example from the handbook: Copycat (CES 127) and Copycat (TR 83) are functionally identical although the wording changed.
  - Not identical: Rainbow Energy (CES 151) puts 1 damage counter; Rainbow Energy (TR 17) does 10 damage. Damage counters and damage are different mechanics.
  - A newer printing of a card already legal in the format is legal immediately on release (also in the prerelease window). In Doduo this follows the mark list: a new set's mark simply is or is not on the list.
  - Server consequence: **text equality is not enough**, because the handbook's own Copycat example differs in wording. So the server cannot decide this alone. See section 8: automatic name match, then a human-approved reprint list.
- **Banned cards:** none known.
- **Extra-allowed cards:** none known.
- **Card types not allowed:** rule-box Pokémon (D8), multi-prize Pokémon (D3, safety net) and ACE SPEC cards (D7). Stadiums, Tools and Special Energy follow normal rules (Q5 answered).
- **Start dates:** none.

## 5. Rules during a match (only what changes)
| ID | What changes | How it works | Why |
|---|---|---|---|
| P1 | Number of prize cards | Each player sets aside **3** prize cards instead of 6. With a 30-card deck, 7 go to the opening hand and 3 to prizes, leaving 20 to draw. A player wins by taking all 3 prizes (plus the normal wins: no Pokémon left in play, or opponent cannot draw). | faster games for a half-size deck |
| P2 | Opening hand and mulligan | Unchanged: draw 7, normal mulligan if there is no Basic Pokémon in hand. | none |

| E1 | Suggested event timers | 15 minutes for a best-of-1 match, 30 minutes for best-of-3. These are suggestions for organizers. The server enforces no match clock (only the existing per-turn inactivity timer). | keeps rounds short |

## 6. Tricky cases
| Case | Ruling |
|---|---|
| A Pokémon that is one-prize on its card but becomes multi-prize by an effect | The printed card decides legality (no rule box means it is legal). Effects during a match do not change deck legality. |
| A card with the same name in two sets | counts as the same name (D2) |
| Basic Energy count | not counted toward D2; counts toward the 30 (D1) |
| "Basic" in the tagline | Flavor only (Q7 answered). No rule: Stage 1 and Stage 2 Pokémon are allowed, as long as they are one-prize. |

## 7. Differences from normal play (summary)
- 30-card deck instead of 60.
- 2 copies per name instead of 4.
- One-prize Pokémon only.
- 3 prize cards instead of 6.

## 8. How the server builds this (for developers)
| Item | Value |
|---|---|
| Format `key` | `Doduo` |
| Client format slot | the **Standard (`Modified`) button**. Deployment: one server per ruleset; the server's `Standard` format entry in `formats.json` carries this ruleset, as the GLC community server does. Players choose the server in the launcher. No client patch. |
| `formats.json` fields used | `bannedCards`, `extraLegalCards` (if any). `sets` is **not** how Doduo picks cards. |
| New rule fields needed | `deckSize` = 30, `maxCopies` = 2, `maxPrizeValue` = 1, `prizeCount` = 3, **`regulationMarks` = [F, G, H, I, J]** |
| Regulation mark data | the mark exists only in the card data files (`spirit/game/scripts/cards/<SET>/<set>.json`, key `regulationMark`). Nothing in the server reads it today. It must be loaded onto each card (new attribute) before it can be checked. |
| Which marks are loaded today | only D, E and F. Marks G, H, I, J are Scarlet & Violet and newer: **no such sets are loaded**. Until they are imported, a Doduo deck can only contain F-mark cards (SWSH9-12 mostly, plus PGO and CZ) and Basic Energy. |
| Reprint rule (D6) | A card with no legal mark is legal only if a legal-mark printing has the **same name and functionally identical text**. Proposed build: (1) group all loaded cards by name; (2) for each group that has a legal-mark card and an older card, compare normalized effect text; identical text is accepted automatically; (3) different text goes to a report for the owner to rule on, because wording changes can still be functionally identical (the Copycat case); (4) approved rulings are stored in a list (`reprintApproved` in `formats.json`, or `extraLegalCards`) so no code change is needed at rotation. |
| Rotation | change the `regulationMarks` list in `formats.json` (the dashboard formats tab). No code change. |
| Failure type per rule | D1 `ExactSize`, D2 `MaxDuplicates`, D3 `MustNotContain` (list the offenders), D4 `MustContain`, D5 `UnownedCards`, D6 `DeckContainsBannedCards` or `MustNotContain`, D7 `MaxXWithAttribute` (maximum 0 ACE SPEC; the client already shows its own text for this type), D8 `MustNotContain` (list the offenders) |
| Data for D7 and D8 | Rule box: the server already has `has_rule_box` (`spirit/game/content/definitions.py:58`) from card subtypes V, VSTAR, V-UNION, VMAX, GX, EX, Radiant. Gaps: modern lowercase "ex", Tera and Mega ex subtypes are not in the list and the Scarlet & Violet sets are not loaded; **ACE SPEC has no data flag at all** (no match in the server code). Both must be added with the S&V import. |
| Matchmaking queue name | the key of the slot used |
| Client side effects (known) | the 30-card deck shows as incomplete on the deck tile (client treats only 60 as complete); the deck builder still allows 3-4 copies, the server then reports the error; no prize-count code in the client |

## 9. Test decks
| Test | Deck description | Expected result | Rule |
|---|---|---|---|
| T1 | 30 cards, max 2 per name, all one-prize | PASS | D1 D2 D3 |
| T2 | 29 cards, otherwise legal | FAIL (ExactSize) | D1 |
| T3 | 60-card normal deck | FAIL (ExactSize) | D1 |
| T4 | 30 cards with 3 copies of one name | FAIL (MaxDuplicates) | D2 |
| T5 | 30 cards with 12 Basic Energy (no limit) | PASS | D2a |
| T6 | 30 cards including one 2-prize Pokémon | FAIL (offender listed) | D3 |
| T7 | 30 cards, no Basic Pokémon | FAIL (MustContain) | D4 |
| T7c | 30 cards including a Pokémon ex or Pokémon V | FAIL (offender listed) | D8 |
| T7b | 30 cards including one ACE SPEC card | FAIL (offender listed) | D7 |
| T8 | same deck, validated for Standard | FAIL there (size) and PASS here | D1 |
| T9a | 30 cards, every card marked F, G, H, I or J | PASS | D6 |
| T9b | 30 cards including one E-mark card with no newer printing | FAIL (offender listed) | D6 |
| T9d | 30 cards including an E-mark Trainer whose name and text match an F-J printing | PASS (reprint rule) | D6 |
| T9f | an E-mark card with the same name as an F-J card but different effect (the Rainbow Energy case) | FAIL | D6 |
| T9g | an E-mark card with the same name, reworded but same effect, on the approved list | PASS | D6 |
| T9e | 30 cards with Basic Energy (no mark) | PASS | D6 |
| T9c | same deck after the F mark is removed from the list (rotation) | an F-mark card now FAILS; no code change | D6 |
| T9 | match started in Doduo | each player has 3 prize cards and 20 cards left in the deck after the opening hand; taking the 3rd prize wins | P1 |

## 10. Open questions
| # | Question | Owner's answer | Date |
|---|---|---|---|
| Q1 | How many prize cards in Doduo? | 3 | 2026-12-21 |
| Q2 | Opening hand size and mulligan rule? | Normal: 7 cards, normal mulligan | 2026-12-21 |
| Q3 | Is Basic Energy exempt from the 2-copy limit? | Yes, exempt | 2026-12-21 |
| Q4 | Which cards are legal? | By regulation mark F, G, H, I, J ("Standard + 2"); rotates with Standard; next rotation date unknown | 2026-12-21 |
| Q4a | Cards with no regulation mark (Basic Energy, some promos): legal? | Basic Energy always; other unmarked or old-mark cards only if another printing has a legal mark | 2026-12-21 |
| Q4c | Is "another printing of the same card" decided by name alone? | No: same name and functionally identical text (Tournament Handbook 4.1.3); Pokémon rarely apply | 2026-12-21 |
| Q4d | How does the server decide "functionally identical"? Proposed: automatic candidates by name, plus a hand-kept approved list for the final decision (section 8). Agree? | Yes: automatic name and text match, plus an approved list for the final ruling | 2026-12-21 |
| Q4b | Is Standard's current list H, I, J (so Doduo = Standard + G + F)? Please confirm the marks. | Yes: Standard is H, I, J; Doduo is F, G, H, I, J | 2026-12-21 |
| Q5 | Any other card types excluded (ACE SPEC, Stadium, Tool, Special Energy)? | Exclude ACE SPEC and rule-box Pokémon; Stadium, Tool and Special Energy are normal | 2026-12-21 |
| Q10 | Do Radiant Pokémon count as rule-box Pokémon (the server's current list says yes)? | Yes, Radiant is banned too | 2026-12-21 |
| Q6 | Is legality decided by the printed prize value only? | Largely moot: rule-box Pokémon are excluded (D8); legality is decided by the printed card | 2026-12-21 |
| Q7 | What does "Basic" in the tagline mean as a rule? | Flavor only, no deck rule | 2026-12-21 |
| Q8 | Which client format slot does Doduo ride on? | The Standard (Modified) button; one server per ruleset | 2026-12-21 |
| Q9 | Time limit and match length (best of 1 or 3)? | Suggested: 15 min for best of 1, 30 min for best of 3 (guidance only) | 2026-12-21 |

## 11. Change log
| Date | Version | Change |
|---|---|---|
| 2026-12-21 | V0.1 | First draft from the LabSpark READMEs; gaps marked OPEN |
| 2026-12-21 | V0.2 | Q1 answered: 3 prizes |
| 2026-12-21 | V0.3 | Q7 answered: "Basic" is flavor only |
| 2026-12-21 | V0.4 | Q3 answered: Basic Energy exempt from the copy limit |
| 2026-12-21 | V0.5 | Q4 answered: legality by regulation mark F-J ("Standard + 2"), rotates with Standard; added D6 and the regulation-mark data gap |
| 2026-12-21 | V0.6 | Q4a answered: Basic Energy always legal; unmarked or old-mark cards legal only through a legal-mark reprint (new server logic needed) |
| 2026-12-21 | V0.7 | Q4c answered: reprint = same name and functionally identical text (Tournament Handbook 4.1.3); build plan needs a hand-approved list |
| 2026-12-21 | V0.8 | Q4d answered: reprints decided by automatic match plus an owner-approved list |
| 2026-12-21 | V0.9 | Q4b answered: Standard is H, I, J; Doduo is F-J |
| 2026-12-21 | V0.10 | Q5 answered: ACE SPEC excluded (D7); other card types normal |
| 2026-12-21 | V0.11 | Q5 corrected: ACE SPEC and rule-box Pokémon excluded (D7, D8); data gaps noted |
| 2026-12-21 | V0.12 | Q10 answered: Radiant counts as a rule box and is banned |
| 2026-12-21 | V0.13 | Q2 answered: opening hand and mulligan unchanged |
| 2026-12-21 | V0.14 | Q9 answered: suggested timers 15 min (Bo1), 30 min (Bo3) |
| 2026-12-21 | V0.15 | Q8 answered: Standard button, one server per ruleset |
