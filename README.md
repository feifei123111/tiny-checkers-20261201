[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/feifei123111/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/feifei123111/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A 4 KB Python checkers engine (English draughts) for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): bitboard alpha-beta with quiescence through forced captures, transposition table, killer moves, PVS, and a fixed node budget per move (deterministic, no clock). v4 adds a mobility term to the evaluation (the v3 losses were all no-move lockouts) and reallocates the node budget toward the endgame with a long-game decay guard.

Run: `MAKEFUN_ENV_URL=<env> MAKEFUN_TRIAL_SEED=<seed> python3 -P -s main.py`
