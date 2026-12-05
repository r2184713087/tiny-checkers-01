# The strongest checkers engine in 4 KB of Python

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg) ![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/r2184713087/tiny-checkers-01/rank.svg) ![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/r2184713087/tiny-checkers-01/reward.svg)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, 10 places paid; entries close 2026-12-08 04:00 UTC / 12:00 CST).

## What it is

`main.py` (3,890 bytes, Python 3.13 standard library only) is a complete
8x8 English draughts engine that plays the house ladder through the env at
`MAKEFUN_ENV_URL`: bitboard move generation (compulsory captures,
multi-jumps, crowning ends the move), negamax alpha-beta with a
transposition table, history heuristic, capture quiescence and iterative
deepening under a fixed 16,000-node budget per move — never a clock, so
every replay plays the same moves. Evaluation is material (man 100,
king 200) plus advancement, king-centrality and back-rank terms.

## How to run

The trial harness runs it as `python3 -P -s main.py` with
`MAKEFUN_ENV_URL` pointing at the env; it asks for each game, sends its
moves (`c3d4`, `a3c5e7`) and exits when the trial is done.

## License

MIT — see `LICENSE`.
