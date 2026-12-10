# shortest-path-blitz-01

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact single-source shortest path solver in Python 3.13, standard library only. It reads one case from `/input/<id>.in` and writes one answer line per query to `/output/<id>.out` (stdin/stdout when no input file is present), always exact, never heuristic: CSR adjacency, queries grouped by source, one Dijkstra (binary heap, exact integers) per distinct source that stops as soon as every target asked from that source is settled. Handles parallel edges, self-loops, zero-weight edges and zero cycles, unreachable targets (`-1`), and path totals past 2^53. Deterministic, no network, no API keys.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=k6h0aem7&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
