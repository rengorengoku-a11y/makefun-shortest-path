# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rengorengoku-a11y/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rengorengoku-a11y/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on
large sparse directed graphs with non-negative integer edge weights — as fast
as possible. One Dijkstra run per distinct query source, stopping the moment
that source's last target is settled.

## How it runs

The program is `main.py` at the repository root. It is run once per test
case by Python 3.13 with the standard library only and no network. It reads
the case from `/input/<id>.in` (the only file in `/input`) and writes its
answers to `/output/<id>.out`. Standard input is closed and standard output
is not read in grading, so the program never uses either.

```sh
python3.13 main.py
```

## Input

```
N M Q
u v w        # M lines, directed edge u -> v of weight w
s t          # Q lines, one query each
```

Nodes are numbered `0` to `N-1`. Weights are integers from `0` to `10^12`.

## Output

One line per query, in input order: the exact minimum total weight from `s`
to `t`, or `-1` when `t` is unreachable from `s`. `s = t` answers `0`.

## Method

- **Parse once, fast:** the whole file is split and mapped to integers in one
  pass (`map(int, data.split())`).
- **Flat CSR adjacency:** edges live in two flat lists (`to`, `wt`) behind a
  `head` offset array built by counting sort, so relaxing a node's outgoing
  edges is a tight index loop with no per-edge objects.
- **One Dijkstra per distinct source**, with a binary heap (`heapq`) and
  **exact integers throughout** — no floats anywhere, so path totals past
  2^53 (up to ~10^16 on the hidden tests) stay exact.
- **Early stop:** the search for a source ends as soon as its last asked
  target is settled; it never explores past the targets.
- **Repeated pairs answered once:** queries are grouped by source and
  collapsed by `(source, target)`, so 50,000 queries over 25 pairs cost 25
  settlements.
- **No per-source allocation:** distance arrays are reused across sources
  with a generation stamp, so a test with hundreds of sources pays no
  O(N)-per-source clearing cost.
- **Deterministic:** the same input always produces the same output bytes.

Zero-weight edges and cycles, self-loops, parallel edges (all kept — only
the lightest can win, and Dijkstra finds it), and unreachable targets are
all handled by plain Dijkstra semantics.

## Requirement mapping

| Requirement (brief / rules) | Where it is satisfied |
|---|---|
| Program is `main.py` at repo root, Python 3.13, stdlib only, no network | `main.py` (this file's only dependency is `os` + `heapq`) |
| Reads `/input/<id>.in`, writes `/output/<id>.out`; stdin/stdout unused | `main()` in `main.py` |
| First line `N M Q`, then `M` edges `u v w`, then `Q` queries `s t` | `solve()` parsing in `main.py` |
| Exact integer answers, `-1` when unreachable, `0` for `s = t` | `ans` defaults to `-1`; source settled at distance `0`; integers only, no floats |
| Answers past 2^53 stay exact | No float arithmetic anywhere; Python ints |
| Parallel edges, self-loops, zero-weight edges/cycles | All edges kept in CSR; Dijkstra handles zero weights |
| Fastest CPU time among entries that pass every case | One Dijkstra per source + early stop + pair collapsing + CSR + generation-stamped distances |
| Repository at most 1 MiB, source only | Repo holds only `main.py`, `README.md`, `LICENSE`, `.makefun/owner.json` |
| OSI-approved license | `LICENSE` (MIT) |
| Payout wallet claim file | `.makefun/owner.json` |

## Tests

`test_entry.py` (local only, in the work directory, not part of the graded
repo) runs `main.py` against the kit's four public examples and a generated
holdout suite (random graphs, zero-weight cycles, parallel edges, unreachable
targets, `s = t`, totals past 2^53), comparing byte-for-byte with the kit
references and with an independent slow Dijkstra oracle, and times the
practice case.

## License

MIT — see [LICENSE](LICENSE).
