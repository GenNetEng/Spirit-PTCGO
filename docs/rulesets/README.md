# Format rulesets

One page per format, each copied from `TEMPLATE.md`. These pages are the reference for designing the server rules (issues #5, #6, #7 on `GenNetEng/Spirit-PTCGO`). A rule marked OPEN is not built until the owner answers it.

| Format | Page | Status | Server issue |
|---|---|---|---|
| Doduo | `doduo.md` | REVIEW: all questions answered | #5 |
| LTP (Learn To Play) | `ltp.md` | APPROVED: uses the Doduo ruleset, no rules of its own | #5 |
| Buddy Battle | `buddy-battle.md` | REVIEW: all questions answered | #6 |
| Gym Leader Challenge (with pre-evolution update) | `gym-leader-challenge.md` | REVIEW: all questions answered | #7 |

Sources used so far: the LabSpark format READMEs (`ptcgo-launcher/docs/reference/LabSpark/formats/`), `ptcgo-launcher/docs/servers/glc.md` (the GLC server's own setup guide), and the owner's chat answers. Nothing else has been assumed; gaps are OPEN.

Reference digests (read from the web by agents on 2026-12-21; the fetch tool paraphrases pages, so verify against the live site): `reference/glc-guide.md`, `reference/glc-ban-list.md`.

Deployment decision (2026-12-21): one server per ruleset. Each server's `Standard` (`Modified`) entry in `formats.json` holds its ruleset; the other client buttons (Expanded, Legacy, Theme) are not used for these formats. Consequence: the server needs a way to select which ruleset it runs (a ruleset file or setting), and formats.json may hold only that ruleset's rules.
