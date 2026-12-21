# Gym Leader Challenge (with the pre-evolution update) — Ruleset

> Tagline: one type, one of each
> Version: V0.8 · Status: DRAFT · Owner: GLC creator (trickygym) for the format; SparkLab owner for the server · Last changed: 2026-12-21
> Source of truth for the server rules. If this page and the code disagree, this page is right and the code is a bug.

How to read this page: every rule has an ID. Plain words first. "OPEN" means the owner has not decided yet; do not build an OPEN rule.

## 1. In one paragraph
Gym Leader Challenge (GLC) is a casual 60-card format where you build like a Gym Leader: all your Pokémon share one type, and you may use only one card of each name. Cards with a rule box and ACE SPEC cards are not allowed. The update, proposed by the format's creator (trickygym, GLC Discord, 2026-12-18), lets a deck use up to 2 **mismatched pre-evolutions**: Pokémon of another type that evolve into your deck's type (Steelix with Onix, Tyranitar with Larvitar, Jolteon with Eevee). Reason given: Dark and Metal decks are hurt because their big Pokémon have off-type pre-evolutions, and the gap grows as new cards come out. The GLC base rules come from the GLC server's setup guide; the rest is OPEN.

## 2. Quick facts
| Fact | GLC | Normal Pokémon TCG | Rule ID |
|---|---|---|---|
| Cards in a deck | 60 | 60 | G1 |
| Copies of one card name | 1 (Basic Energy exempt) | 4 | G2 |
| Pokémon types in a deck | 1; plus up to 2 off-type pre-evolutions; Colorless counts as a type; a dual-type card matches if one type matches | any | G3, G4 |
| Rule-box cards | not allowed | allowed | G5 |
| ACE SPEC cards | not allowed | 1 per deck | G6 |
| Prize cards | 6 | 6 | none |

## 3. Deck rules
| ID | Rule (plain words) | Legal example | Illegal example | Message shown to the player |
|---|---|---|---|---|
| G1 | The deck has exactly 60 cards. | 60 | 59 | existing size message |
| G2 | One card of each name. Basic Energy is exempt; Special Energy is not. | 1 Pikachu, 20 Basic Lightning Energy | 2 Pikachu | "GLC allows one card of each name: <names>." |
| G3 | **One type.** Every Pokémon in the deck has the deck's type. The deck's type is the most common type among the deck's final evolutions (Pokémon that do not evolve further); the player does not choose it. On a tie, the deck is legal if either tied type makes it legal (Q15). A dual-type Pokémon matches if one of its types is the deck's type. Colorless is a type like any other. The only exception is G4. | all Lightning Pokémon; a Lightning/Fire dual-type in a Lightning deck | a Fire Pokémon in a Lightning deck; a Colorless Pokémon in a Lightning deck | "GLC decks use one Pokémon type. Off-type cards: <names>." |
| G4 | **Mismatched pre-evolutions (the update).** The deck may contain **up to 2 Pokémon that are mismatched pre-evolutions** (their type is not the deck's type). They can be one 3-stage line (Larvitar and Pupitar, both Fighting, for Tyranitar in a Dark deck) or two separate 2-stage lines (Onix for Steelix, and Drilbur for Excadrill, in a Metal deck). Conditions: **(a)** the **final evolution** of each such line is the deck's type and is in the deck; **(b)** a pre-evolution may **not** mismatch if a matching one exists for that Pokémon (looked up in the cards loaded on the server, Q12). | Metal deck with Onix + Steelix and Drilbur + Excadrill; Dark deck with Larvitar + Pupitar + Tyranitar; Lightning deck with Eevee + Jolteon | three mismatched pre-evolutions; a mismatched Larvitar when a Dark-type Larvitar is loaded; Eevee with no Jolteon in the deck | "A GLC deck may have at most 2 off-type pre-evolutions, and each needs its final evolution in the deck's type: <names>." |
| G5 | No card with a rule box: Pokémon ex, EX, V, VSTAR, VMAX, GX, BREAK, Radiant, Prism Star (and Tag Team and Mega ex, assumed). Ancient Trait Pokémon are not affected (GG8). | none | Pikachu V | "GLC does not allow rule-box cards: <names>." |
| G6 | No ACE SPEC cards. | none | an ACE SPEC Trainer | "GLC does not allow ACE SPEC cards: <names>." |
| G7 | At least 1 Basic Pokémon, and you own all the cards (normal play). | | | existing messages |
| G8 | **Restricted Trainers.** At most one of Boss's Orders or Lysandre, and at most one of Professor's Research, Professor Sycamore or Professor Juniper, in the deck (GG15). | 1 Boss's Orders + 1 Professor's Research | Boss's Orders and Lysandre together | "GLC allows only one of: <names>." |
| G9 | **Item-based Pokémon are exempt from the one-type rule.** Pokémon that are played as Items (Robo Substitute, Unidentified Fossil, Lillie's Pokédoll) are legal in any deck (GG14). | Unidentified Fossil in a Fire deck | none | none |

## 4. Card pool
- **Allowed cards (Q4, checked against the GLC guide):** every card from Black & White (2011) onward, minus the GLC ban list. Regulation marks do not matter. Exceptions from the guide: from the Classic Collection set only Reshiram and Zekrom are legal; Trading Card Game Classic cards are not legal except reprints of GLC-legal cards (for example Ultra Ball); cards that say they cannot be used in official tournaments are not legal. The GLC server says every account owns every GLC card. Today the server's `Expanded` entry lists BW1 and the SWSH sets only, so the pool is smaller than real Expanded until more sets are imported.
- **Banned cards:** the GLC ban list (13 cards, see `reference/glc-ban-list.md`; checked 2026-12-21). **Cards banned in Standard or Expanded are legal in GLC unless they are on the GLC list** (guide, GG16). So the official Expanded ban list does **not** apply to GLC (Q5, confirmed by the owner).
- **Extra-allowed cards:** none known.
- **Types:** every Pokémon type counts, Colorless included as a type of its own. A dual-type Pokémon (some older sets) matches if at least one of its types is the deck's type (Q6). The server stores a card's types as a list (`elements`), so dual types are supported in the data.

## 5. Rules during a match
No changes known. Evolving Eevee into an off-type Jolteon already works in the engine (evolution matches by name, not by type). 6 prizes, normal opening hand and mulligan (Q1).

## 6. Tricky cases
| Case | Ruling |
|---|---|
| Eevee (Colorless) in a Lightning deck with Jolteon | Allowed (G4): Eevee is one mismatched pre-evolution, Jolteon the final evolution |
| Eevee in a Lightning deck with no Jolteon | Not allowed: the final evolution must be in the deck (G4a) |
| Eevee in a Lightning deck with Jolteon and Flareon (Fire) | Not allowed: Flareon is a Fire Pokémon in a Lightning deck (G3); only pre-evolutions may mismatch |
| Several Eeveelutions of the deck's type with one Eevee | Does not arise: GLC is singleton and each type has one Eeveelution; Eevee counts once (Q14) |
| Larvitar (Fighting), Pupitar (Fighting), Tyranitar (Dark) in a Dark deck | Allowed: 2 mismatched pre-evolutions, so nothing else may mismatch |
| Onix and Drilbur in a Metal deck with Steelix and Excadrill | Allowed: 2 mismatched pre-evolutions in two lines |
| A third mismatched pre-evolution | Not allowed |
| A matching pre-evolution exists in the loaded cards | The mismatched one is not allowed (G4b); use the matching one |
| Colorless Pokémon in a Fire deck | Off-type; allowed only as one of the up to 2 mismatched pre-evolutions (G4) |
| Dual-type Fire/Water Pokémon in a Fire deck | Allowed: one type matches |

## 6a. Event guidance (not enforced by the server)
The guide recommends: single-game Swiss rounds 40 minutes (+1 turn), best of three 90 minutes (+1 turn). Proxies discouraged; organizers decide (GG20-GG25). Weakness and Resistance are used as normal (GG10).

## 6b. What the official GLC guide does not say (checked 2026-12-21)
The guide (`reference/glc-guide.md`) is silent on how a deck's type is determined, how Colorless is treated, and on any pre-evolution or mismatched pre-evolution rule. Those come from the creator's proposal (Discord 2026-12-18) and the owner's answers, not from the published guide. Rules G1-G2, G5, G6, G8, G9 and the dual-type rule match the guide.

## 7. Differences from normal play (summary)
- One type per deck, with up to 2 mismatched pre-evolutions.
- One card per name (Basic Energy exempt).
- No rule-box cards and no ACE SPEC cards.
- One Boss's Orders or Lysandre, and one Professor-type supporter.

## 8. How the server builds this (for developers)
| Item | Value |
|---|---|
| Format `key` | `GLC` |
| Client format slot | the **Standard (`Modified`) button**. Deployment: one server per ruleset; the server's `Standard` format entry in `formats.json` carries this ruleset, as the GLC community server does. Players choose the server in the launcher. No client patch. |
| Where GLC rules live today | **not in this repo.** The GLC server is a fork of Spirit and enforces G1-G6 itself. **Decided (Q11): build all GLC rules in this fork as a ruleset** on the per-format rule fields (issues #5 and #7). |
| New rule fields needed | `singleton`, `oneType`, `maxMismatchedPreEvolutions` = 2, `forbidRuleBox`, `forbidAceSpec` (or one rules object); builds on #5 |
| Data used by G3 and G4 | each card's types (`elements`), `EVOLUTION_LOGIC_NAME`, `EVOLUTION_LOGIC_FROM`. Build the deck's evolution chains; count final evolutions per type to get the deck type; list the pre-evolutions whose types do not match; require at most 2; for each, require the line's final evolution in the deck type and present; require that no loaded card of the matching type could replace that pre-evolution |
| Restricted Trainers (G8) | two groups of card names, one card per group. A new per-format rule field or a hand-written list in the format |
| Item-based Pokémon (G9) | a hand-written list of card names exempt from G3, because the server has no flag |
| Rule-box detection | `has_rule_box()` (`spirit/game/content/definitions.py:58`); gap: modern lowercase "ex", Tera and Mega ex subtypes, and no ACE SPEC flag at all (needed for G6) |
| Failure type | G2 `MaxDuplicates`, G3 `MaxUniqueAttributeValues`, G4 `MustNotContain`, G5 `MustNotContain` or `MaxXWithAttribute`, G6 `MaxXWithAttribute` |
| Client side effects (known) | none for these rules; the deck builder checks only the 4-copy cap, Basic presence, 60 cards and ownership |

## 9. Test decks
| Test | Deck description | Expected result | Rule |
|---|---|---|---|
| T1 | 60 cards, all Lightning, singleton, no rule box | PASS | G1-G6 |
| T2 | same deck with one Fire Pokémon | FAIL (G3) | G3 |
| T2b | Lightning deck with a Lightning/Fire dual-type Pokémon | PASS | G3 |
| T2c | Lightning deck with a Colorless Pokémon that is not a mismatched pre-evolution | FAIL | G3 |
| T3 | Lightning deck with Eevee and Jolteon | PASS | G4 |
| T4 | Lightning deck with Eevee, no Jolteon | FAIL (final evolution missing) | G4a |
| T5 | Dark deck using an off-type Larvitar although a matching Dark-type Larvitar is loaded | FAIL | G4b |
| T5b | Metal deck with Onix, Steelix, Drilbur and Excadrill | PASS (2 mismatched) | G4 |
| T5c | Metal deck with a third mismatched pre-evolution | FAIL | G4 |
| T5d | Dark deck with Larvitar, Pupitar and Tyranitar | PASS (2 mismatched) | G4 |
| T6 | duplicate non-energy card | FAIL (G2) | G2 |
| T6b | 20 Basic Lightning Energy | PASS | G2 |
| T7 | Pokémon V in the deck | FAIL (G5) | G5 |
| T8 | ACE SPEC in the deck | FAIL (G6) | G6 |
| T8b | Boss's Orders and Lysandre in one deck | FAIL (G8) | G8 |
| T8c | Unidentified Fossil in a Fire deck | PASS (G9) | G9 |
| T9 | match: evolve Eevee into Jolteon | evolution succeeds | engine |

## 10. Open questions
| # | Question | Owner's answer | Date |
|---|---|---|---|
| Q1 | Prize count and other match rules: normal? | Yes, normal | 2026-12-21 |
| Q2 | Is Basic Energy exempt from singleton? | Yes, exempt | 2026-12-21 |
| Q3 | How is the deck's type decided? | The most common type among the final evolutions | 2026-12-21 |
| Q4 | Which sets or cards are legal? | The Expanded rules (owner). Card pool is Black & White onward minus the GLC ban list (13 cards); Expanded bans do not apply | 2026-12-21 |
| Q5 | Ban list? | GLC ban list only (13 cards); Standard and Expanded bans do not apply | 2026-12-21 |
| Q6 | Is Colorless a type? Dual-type Pokémon? | Colorless is a type; dual-type legal if one type matches | 2026-12-21 |
| Q7 | Does the exception cover pre-evolutions only? | Yes; the final evolution must be the deck's type | 2026-12-21 |
| Q9 | What exactly does the update allow? | From the creator: mismatched pre-evolutions, final evolution in the deck type and in the deck; none if a matching one exists | 2026-12-21 |
| Q10 | Which client slot does GLC ride on? | The Standard (Modified) button; one server per ruleset | 2026-12-21 |
| Q11 | Where does the code live: this fork, or the GLC server? | In this fork, as a ruleset | 2026-12-21 |
| Q12 | Where does the server look for a matching pre-evolution? | In the loaded card pool | 2026-12-21 |
| Q13 | "At most 2 Pokémon per deck": what does it count? | Up to 2 mismatched pre-evolutions, as one 3-stage line or two 2-stage lines | 2026-12-21 |
| Q14 | Eevee: do several Eeveelutions of the deck type share the one mismatched Eevee? | Not applicable: singleton format | 2026-12-21 |
| Q15 | Tie between two types in the most-common-type count: legal if either type works, or illegal? | Legal if either tied type makes the deck legal | 2026-12-21 |

## 11. Change log
| Date | Version | Change |
|---|---|---|
| 2026-12-21 | V0.1 | First draft from the GLC server guide plus the pre-evolution update; gaps OPEN |
| 2026-12-21 | V0.2-V0.7 | Update replaced with the creator's proposal; Q2, Q3, Q6, Q12, Q13 answered |
| 2026-12-21 | V0.8 | File rebuilt cleanly (edit damage); content unchanged |
| 2026-12-21 | V0.9 | Q1 answered: normal match rules |
| 2026-12-21 | V0.10 | Q4 answered: card pool follows the Expanded rules |
| 2026-12-21 | V0.11 | Added guide findings: G8 restricted Trainers, G9 item-based Pokémon, full rule-box list, card pool and ban list per the guide; flagged conflict on Expanded bans |
| 2026-12-21 | V0.12 | Q4/Q5 answered: Black & White onward minus the GLC ban list only |
| 2026-12-21 | V0.13 | Q15 answered: a type tie is legal if either type works |
| 2026-12-21 | V0.14 | Q14 closed: not applicable under singleton |
| 2026-12-21 | V0.15 | Q10 answered: Standard button, one server per ruleset |
| 2026-12-21 | V0.16 | Q11 answered: GLC rules are built in this fork |
