# tiny-checkers-makefun

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/boredbodat/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/boredbodat/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in under 4 KB of standard-library
Python 3.13, for make.fun's Tiny Checkers bounty. `main.py` generates
moves under the env's rules (compulsory captures, multi-jumps, crowning
ends the move) and picks each one by iterative-deepening alpha-beta
negamax with capture quiescence, best-move and history ordering, and an
evaluation of material, advancement, king centrality and trades when
ahead. Every move searches a fixed 7,000-node budget, with no clock and
no randomness, so a replay plays the same games; a lone legal move is
played at once. It reads `MAKEFUN_ENV_URL` and plays every game the env
serves.

## Run it

```sh
# from the unpacked make.fun kit directory
node cli/makefun.mjs grade-local --kit . --bot /path/to/tiny-checkers-makefun --driver docker
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=0esndmrq&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
