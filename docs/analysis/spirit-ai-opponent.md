# Spirit's AI opponent: how it works, and what raising its difficulty would take

- Date: 2026-12-21. Evidence: Spirit source read (`spirit/game/session/ai_player.py`, `game_session.py`, `manager.py`, `legal_actions.py`, `spirit/tools/*`), a search of the decompiled client for single-player code. Nothing was run. Companions: `spirit-architecture-and-security.md` (engine layout), `ptcgo-client-bundle.md`.

## 1. Short answers

- **Is it trained on decks?** No. There is no machine learning, no training data, and no deck-specific logic.
- **Is it logic-based?** Barely. It is a stub that makes no decisions. A "difficulty" does not exist, so there is nothing to turn up.
- **Can difficulty be raised for testing?** Not by a setting. It needs a new decision layer. Spirit already has the key ingredient, a function that lists every legal action, so a rule-based bot is a realistic project. See section 4.

## 2. What exists

| Piece | Behavior | Source |
|---|---|---|
| `AIPlayer` class | 31 lines. `send_packet` ignores everything except calling a board-model update that is `pass`. `prompt_selection` picks the first valid target. | `session/ai_player.py` |
| Main-phase turn | **The AI takes no actions. It ends its turn immediately.** Comment: "The AI takes no main-phase actions yet; it simply passes." It still draws each turn and takes the standard turn bookkeeping. | `game_session.py` `_run_player_turn` |
| Prompts it faces | Hardcoded first choice: button dialogs return index 0, selections return the first N valid entries, prize picks take the first N. | `game_session.py` (about 12 `isinstance(player, AIPlayer)` branches) |
| Coin flip | Calls heads or tails with `random.choice`, always picks "go first" option 0, after a 1.5 s delay. | `_simulate_ai_coin_flip_call`, `_simulate_ai_go_first_call` |
| Waits | A prompt no simulation answers times out after 15 s (`AI_PROMPT_GRACE_SECONDS`) so the game cannot hang. | `game_session.py:161` |
| Solo (practice) match | `RequestSinglePlayerMatch` starts a session against `mock_ai_bot`. The AI's deck is `{}` ("Standard bot deck" comment, none supplied). `solitaireID` (default `basic_bot_id`) is stored but never used to choose a deck or skill. | `session/manager.py:190-215`, `packets/handlers/matchmaking.py:39` |
| Headless test harness | `effect_smoke.py` and `engine_selftest.py` (about 3,100 lines) run two `AIPlayer`s with no network or DB and drive scripted scenarios with hard assertions. They test card effects and engine features, not play strength. | `spirit/tools/` |

Implications:
- A practice match today is a human against an opponent that never acts. With the empty deck, the AI's deck handling is unverified (it likely cannot even set up a board). **Treat solo mode as non-functional until it is run.**
- No decks, set lists, or card scripts feed the AI. Nothing trains on decks.
- The client side holds no AI. The client sends `RequestSinglePlayerMatch` and renders what the server says. The original game's AI (Trainer Challenge opponents) ran on Dire Wolf's servers and is not in this repo or the client bundle.

## 3. What is already available to build on

- `compute_legal_actions(board, turn_state, player_id, game_id)` (`legal_actions.py:424`) returns every legal main-phase play as `targetMap` entries: play Basic, evolve, attach energy, use trainer, use ability, attack, retreat, attach tool, stadium, and so on (action constants at `legal_actions.py:53-67`). This is the exact action list a human is offered, so a bot choosing from it cannot make an illegal play.
- `_parse_action_reply` and `_apply_player_action` already accept a reply of `[[entityID, actionID], [targets]]`. A bot only has to produce that reply.
- The engine runs headless (see the harness), so bots can play each other with no client, which is what automated testing needs.
- `ThemeDeckRegistry` (`decks/theme_decks.py`) holds approved decklists that could serve as bot decks.

## 4. What raising difficulty would take

Server only. No client work: the client just renders server messages.

1. **Give the bot a deck.** Resolve `solitaireID` to a decklist (a theme deck, a format-legal list, or a JSON file) instead of `{}`. Required before anything else.
2. **Level 1, random legal bot.** At each offer pick a random entry from `compute_legal_actions`, end turn when none is left or a cap is hit. Useful as a crash and soak test of card scripts; plays badly.
3. **Level 2, greedy rule bot.** Fixed priority list: play Basics to the bench, evolve, attach energy to the attacker, play draw trainers first, attack with the highest damage, retreat only when stuck. The data needed (HP, damage, energy cost, prize value, stage) is in the card attributes. A few hundred lines.
4. **Level 3, rules plus lookahead.** Score the board after each candidate action (damage dealt, KO chance, prize race, hand and energy economy) and pick the best. Needs a way to evaluate a move without committing it. The engine mixes rules with network sends (`effects.py` builds wire messages; `game_session.py` imports the DB), so there is **no cheap state clone**; a simulator would need the headless harness path or a rules-only core. This is the hard step.
5. **Level 4+, search or learning (MCTS, self-play).** Not realistic on this engine without separating pure rules from I/O first. Training would also need thousands of fast headless games, so the engine's speed becomes a constraint. Out of scope until step 4 exists.

Difficulty knobs that fall out naturally: policy level (2 versus 3), random-mistake rate, deck quality (theme deck versus a tuned list), and think-time delay (the 1.5 s waits). Expose them through `solitaireID` or a server setting.

Smaller prerequisites and risks:
- Prompt handlers use "first valid" shortcuts (about a dozen branches). A smarter bot should choose targets by value (which Pokemon to attach to, which prize, which discard), not index 0.
- Many cards are hand-coded (`scripts/cards`, 3,080 files). Unscripted cards just deal printed damage, so a bot may mis-evaluate a card whose effect is missing. `spirit/tools/effect_coverage.py` could report how many (not run).
- `receive_player_action` has an unfinished branch (`TODO(bratah123): Feed selection into Game Engine rules`), so verify AI replies reach the engine after the first prompt.

## 5. Recommendation for testing

1. Run a solo match once to see what actually happens with the empty AI deck.
2. Build step 1 and step 2 together (deck plus random legal bot): a few days of work at most, immediately useful as a randomized crash test across all card scripts and all formats.
3. Add the greedy rule bot (step 3) when you want a meaningful opponent for balance and format testing (for example Doduo and Buddy Battle rules).
4. Decide on lookahead only after the engine's pure-rules and I/O parts are separated; do not start with learning.
