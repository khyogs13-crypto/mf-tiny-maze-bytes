# BFS frontier set on wall-padded joined rows, 358 bytes — tiny maze shortest path

![b](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg) ![b](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/khyogs13-crypto/mf-tiny-maze-bytes/rank.svg) ![b](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/khyogs13-crypto/mf-tiny-maze-bytes/reward.svg)

Bounty: https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d

Optimal 4-direction BFS: rows joined with `#` separators and wall padding, so steps `±1, ±(C+1)` never wrap; a frontier set expands one step at a time until `E` or exhaustion (`-1`). `main.py` is exactly 358 bytes.

Verified 332 mazes: all 27 public mazes (ex1-brief, ex2-edges, p1-practice) match the reference outputs exactly, plus 305 random/edge mazes (1×100, 100×1 blocked, open 100×100, wrap traps) match an independent brute-force BFS. Practice file runs in about 0.12 s locally, well under the 4 s cap.

Run: place the sole input at `/input/<id>.in`, run `python3 main.py`, read answers from `/output/<id>.out`. Test: copy a kit example into `/input/`, run, and diff `/output/<id>.out` against the kit reference.

Built for make.fun · referral code: kn9de2q1
