[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/breaky443-sudo/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/breaky443-sudo/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine (4 KB)

A checkers (English draughts) engine in one file of Python, 4,057 bytes.
It plays the make.fun house ladder over HTTP (`MAKEFUN_ENV_URL`).

Design: negamax alpha-beta with iterative deepening on a fixed node
budget (20,000 nodes a move, never a clock), a transposition table,
capture quiescence, and a static eval of material (man 100, king 130)
plus piece-square terms (advancement, back-rank guard, centre).

Deterministic: the same positions always get the same moves.

Entry for make.fun competition `tiny-checkers-01-run-20261201`:
https://make.fun/bounty/tiny-checkers-01-run-20261201
