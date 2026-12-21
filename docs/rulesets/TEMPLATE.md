# <Format name> — Ruleset

> Tagline: <one short line>
> Version: <V0.1> · Status: <DRAFT | REVIEW | APPROVED> · Owner: <name> · Last changed: <date>
> Source of truth for the server rules. If this page and the code disagree, this page is right and the code is a bug.

How to read this page: every rule has an ID (like `D1`). Plain words first. "OPEN" means the owner has not decided yet; do not build an OPEN rule.

## 1. In one paragraph
<Who it is for, what makes it different, in 3 sentences. No jargon.>

## 2. Quick facts
| Fact | This format | Normal Pokémon TCG | Rule ID |
|---|---|---|---|
| Cards in a deck | | 60 | |
| Copies of one card name | | 4 | |
| Prize cards each player sets aside | | 6 | |
| Opening hand | | 7 | |
| Bench size | | 5 | |
| Card types not allowed | | none | |
| Which sets are allowed | | depends on format | |
| Time limit or match length | | 50 min, best of 3 (events) | |

## 3. Deck rules
A deck is legal only if **every** rule below passes. Each rule has an example and the message the player sees.

| ID | Rule (plain words) | Legal example | Illegal example | Message shown to the player |
|---|---|---|---|---|
| D1 | | | | |

## 4. Card pool (which cards may be used)
- **Allowed sets:** 
- **Banned cards:** 
- **Extra-allowed cards (exceptions):** 
- **Card types or labels not allowed (for example rule-box, ACE SPEC):** 
- **Start dates (a set becomes legal on a date):** 

## 5. Rules during a match (only what changes)
| ID | What changes | How it works | Why |
|---|---|---|---|
| P1 | | | |

## 6. Tricky cases
Cards or situations where the rule needs a ruling. Each gets one clear answer.
| Case | Ruling |
|---|---|
| | |

## 7. Differences from normal play (summary)
- 

## 8. How the server builds this (for developers)
| Item | Value |
|---|---|
| Format `key` | |
| Client format slot it rides on (the client only knows Standard/`Modified`, Expanded, Legacy, Unlimited, ThemeDeck) | |
| `formats.json` fields used (`sets`, `bannedCards`, `extraLegalCards`, `legalFrom`, and new rule fields) | |
| New rule fields needed | |
| Failure type per rule (`ExactSize`, `MaxDuplicates`, `MaxXWithAttribute`, `MaxUniqueAttributeValues`, `DeckContainsBannedCards`, `MustNotContain`, `MustContain`, `MinSize`, `MaxSize`) | |
| Matchmaking queue name | |
| Client side effects (known) | |

## 9. Test decks
Every rule needs at least one passing and one failing deck. These become automated tests.
| Test | Deck description | Expected result | Rule |
|---|---|---|---|
| T1 | | PASS / FAIL (message) | |

## 10. Open questions
| # | Question | Owner's answer | Date |
|---|---|---|---|
| Q1 | | | |

## 11. Change log
| Date | Version | Change |
|---|---|---|
