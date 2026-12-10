"""Fast exact single-source shortest path solver (Python 3.13, stdlib only).

Reads one case from /input/<id>.in (the only file in /input) and writes one
answer line per query to /output/<id>.out. When /input holds no .in file
(local runs only; grading always mounts /input) it reads standard input and
writes standard output.

Input: first line N M Q, then M lines "u v w" (a directed edge from u to v of
weight w, 0 <= w <= 10**12), then Q lines "s t" (a query). Nodes are 0..N-1.
Output: Q lines in query order, the exact minimum total weight of a directed
path from s to t, or -1 when t is unreachable; s == t answers 0. Weights are
exact integers (paths can pass 2**53), never floats.

Method: the graph is stored once as CSR adjacency (one pass counts
out-degrees, one pass fills the edge arrays), queries are grouped by source,
and one Dijkstra (binary heap, exact ints) runs per distinct source, stopping
the moment every target asked from that source is settled. Duplicate (s, t)
pairs are answered once. Parallel edges, self-loops and zero-weight edges
(including zero cycles) are all handled: nothing is dropped, nothing is
pre-filtered, and a node's distance is fixed only when it is popped.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    # CSR adjacency: off[u]..off[u+1] indexes u's outgoing edges in to/w.
    deg = [0] * n
    idx = 3
    for _ in range(m):
        deg[nums[idx]] += 1
        idx += 3
    off = [0] * (n + 1)
    for i in range(n):
        off[i + 1] = off[i] + deg[i]
    to = [0] * m
    w = [0] * m
    cur = off[:-1]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        p = cur[u]
        to[p] = nums[idx + 1]
        w[p] = nums[idx + 2]
        cur[u] = p + 1
        idx += 3

    # Group queries by source; s == t is 0 without any search.
    ans = [None] * q
    by_src = {}
    base = 3 + 3 * m
    for j in range(q):
        s = nums[base + 2 * j]
        t = nums[base + 2 * j + 1]
        if s == t:
            ans[j] = 0
        else:
            tgt = by_src.get(s)
            if tgt is None:
                by_src[s] = {t: [j]}
            else:
                lst = tgt.get(t)
                if lst is None:
                    tgt[t] = [j]
                else:
                    lst.append(j)

    # One Dijkstra per distinct source, early-stopping at its last target.
    # Heap and adjacency bindings are localized: the inner loop runs hot
    # (up to ~160k relaxations per test) and a global lookup per pop/push
    # costs measurable time at that scale.
    pop = heappop
    push = heappush
    for s, targets in by_src.items():
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(targets)
        tgt_get = targets.get
        while heap and remaining:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            lst = tgt_get(u)
            if lst is not None:
                for j in lst:
                    ans[j] = du
                remaining -= 1
                if not remaining:
                    break
            ou = off[u]
            oe = off[u + 1]
            for k in range(ou, oe):
                v = to[k]
                nd = du + w[k]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        if remaining:
            for lst in targets.values():
                if ans[lst[0]] is None:
                    for j in lst:
                        ans[j] = -1

    return ans


def main():
    in_path = None
    case_id = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                in_path = "/input/" + name
                case_id = name[:-3]
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        out = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + case_id + ".out", "wb") as f:
            f.write(("\n".join(map(str, out)) + "\n").encode())
    else:
        out = solve(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(map(str, out)) + "\n")


if __name__ == "__main__":
    main()
