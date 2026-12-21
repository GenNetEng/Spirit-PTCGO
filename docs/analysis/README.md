# Analysis notes index

All notes are discovery only (no decisions, nothing run unless stated). Dates 2026-12-18 to 2026-12-21.

| Note | Covers |
|---|---|
| `spirit-architecture-and-security.md` | Server topology, engine layout, auth, secrets |
| `spirit-http-api.md` | HTTP endpoint reference |
| `ptcgo-client-bundle.md` | The frozen macOS client: layout, assemblies, capabilities, decompile findings (formats, deck rules, set `legalFormats`, prize setup, cosmetic fix effort) |
| `new-format-creation.md` | Server only versus client patch for a new format |
| `sparklab-formats-feasibility.md` | LTP, Doduo, Buddy Battle and the GLC pre-evolution rule: what each needs |
| `spirit-ai-opponent.md` | The AI opponent: stub today, and what a stronger one would take |

The decompiled client source is not stored in the repo. Method: ILSpy `ilspycmd` on `dotnet` 11 (see `ptcgo-client-bundle.md` section 6 header).
