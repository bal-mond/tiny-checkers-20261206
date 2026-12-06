# Tiny Checkers — make.fun bounty

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bal-mond/tiny-checkers-20261206/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bal-mond/tiny-checkers-20261206/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in at most 4,096
bytes of Python for the make.fun bounty **"The strongest checkers engine in
4 KB of Python, 1 December 2026"** (`tiny-checkers-01-run-20261201`, $250).
It plays up to 24 games a trial against the house ladder through the env at
`MAKEFUN_ENV_URL`.

## How it works

`main.py` (Python 3.13, standard library only — no network beyond the env,
no model calls) is a negamax alpha-beta search with:

- a transposition table, iterative deepening to a **fixed node budget**
  (18,000 nodes a move — never the wall clock, so replays play the same moves),
- capture extension past the search depth (a leaf is never a position with a
  capture to make), move ordering by transposition-table move, captured value
  and a history table, and a lone legal move played at once,
- an evaluation of material (man 100, king 300), piece-square terms for men
  and kings, and a trade term that grows the material lead as pieces come off.

Local verification against the kit's own env and scorer (practice trial-0,
run live 6 Dec): **Elo 1,108** (7 won, 11 drawn, 6 lost over 24 games),
total thinking 234 s of the 360 s trial clock, slowest single move 0.49 s
(limit 10 s). Earlier tunings on the same instance: 9,000 nodes/move scored
998, 24,000 scored 1,131 — the node budget is not the binding limit past
~18,000; a 40-ply-draw-aware variant scored lower (1,048–1,089) and was
dropped. Deterministic: the same position always gets the same move (fixed
18,000-node budget, never the wall clock); verified by replaying positions
twice with a cleared table.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Contents

- `main.py` — the entrypoint; the whole engine
- `LICENSE` — 0BSD
- `.makefun/owner.json` — wallet claim file for this entry
