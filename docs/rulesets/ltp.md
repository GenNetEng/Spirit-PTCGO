# LTP (Learn To Play) — Ruleset

> Tagline: Complete decks under $5
> Version: V1.0 · Status: APPROVED (no rules of its own) · Owner: SparkLab · Last changed: 2026-12-21
> Source of truth for the server rules. If this page and the code disagree, this page is right and the code is a bug.

## 1. In one paragraph
LTP stands for Learn To Play. It is the entry-level SparkLab offer: ready-made, complete decks under $5, built from Mega Evolution bulk cards and generic trainers, so a new player can start at once. **LTP has no ruleset of its own. It uses the Doduo ruleset exactly (see `doduo.md`).** LTP decks are ordinary Doduo decks that SparkLab publishes as pre-made lists.

## 2. What this means
| Question | Answer |
|---|---|
| Deck size, copy limit, prizes, card pool, regulation marks, excluded cards | exactly as Doduo (D1-D8, P1, P2, C1) |
| Does the server need any LTP-specific rule or queue? | No |
| Is there an approved-card allowlist? | No. An LTP deck is legal if it is a legal Doduo deck |
| Is the $5 price cap checked by the server? | No. The server has no price data. The cap is a promise of the published LTP deck lists |
| Where do LTP deck lists live? | Outside the server rules: SparkLab publishes them (content, not code) |

## 3. Server work for LTP
- **Rules:** none. Everything comes from issue #5 (Doduo).
- **Optional content:** import the Mega Evolution sets so the published LTP lists can be built on the server. Not required for the Doduo rules to work. Check that Mega mechanics work in the engine first.
- **Optional:** ship the published LTP lists as theme decks or sample decks. Not decided.

## 4. Test decks
LTP has no tests of its own. Any published LTP list must pass the Doduo validator; add each list as a Doduo PASS test when it exists.

## 5. Open questions
| # | Question | Owner's answer | Date |
|---|---|---|---|
| Q1 | Are the LTP deck size and copy limit exactly Doduo's? | Yes | 2026-12-21 |
| Q2 | What is the approved LTP card pool? | None. LTP uses the Doduo ruleset only; no pool of its own | 2026-12-21 |
| Q6 | Is LTP a sub-format of Doduo? | A subset of Doduo; no separate ruleset | 2026-12-21 |
| Q7 | Should the published LTP lists be shipped to players as sample or theme decks? | | |

## 6. Change log
| Date | Version | Change |
|---|---|---|
| 2026-12-21 | V0.1 | First draft: Doduo plus an approved pool |
| 2026-12-21 | V1.0 | Owner: LTP is Learn To Play and needs no ruleset of its own; uses Doduo exactly |
