"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads the one case from /input/<id>.in and writes one answer line per query
to /output/<id>.out. Standard input is not used and standard output is not
read; the program runs once per test case.

Method: one Dijkstra run per distinct query source (binary heap, exact
integers throughout -- no floats anywhere, so totals past 2**53 stay exact),
stopping as soon as every target asked from that source is settled. Queries
that repeat the same (source, target) pair are answered once. The graph is
stored once as a flat CSR (compressed sparse row) adjacency so relaxation is
a tight index loop, and per-source distance arrays are reused with a
generation stamp instead of being re-allocated and cleared for every source.
Targets are marked with the same stamp, so a settled node that is not a
target costs no dictionary lookup at all.

Standard library only. Deterministic: the same input always produces the
same output bytes.
"""

import os
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # ---- Build flat CSR adjacency: head[u]..head[u+1] indexes to[] / wt[]. ----
    deg = [0] * n
    for i in range(m):
        deg[nums[3 + 3 * i]] += 1
    head = [0] * (n + 1)
    for v in range(n):
        head[v + 1] = head[v] + deg[v]
    to = [0] * m
    wt = [0] * m
    cur = head[:n]
    for i in range(m):
        u = nums[3 + 3 * i]
        p = cur[u]
        cur[u] = p + 1
        to[p] = nums[3 + 3 * i + 1]
        wt[p] = nums[3 + 3 * i + 2]

    # ---- Group queries by source; collapse repeated (source, target) pairs. ----
    base = 3 + 3 * m
    by_src = {}
    for j in range(q):
        s = nums[base + 2 * j]
        t = nums[base + 2 * j + 1]
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [j]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [j]
            else:
                lst.append(j)

    # ---- One Dijkstra per distinct source, early stop at its last target. ----
    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    mark = [0] * n
    gen = 0
    for s, targets in by_src.items():
        gen += 1
        for t in targets:
            mark[t] = gen
        dist[s] = 0
        seen[s] = gen
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = heappop(heap)
            if seen[u] != gen or d != dist[u]:
                continue
            if mark[u] == gen:
                for j in targets[u]:
                    ans[j] = d
                remaining -= 1
                if remaining == 0:
                    break
            au = head[u]
            bu = head[u + 1]
            for i in range(au, bu):
                v = to[i]
                nd = d + wt[i]
                if seen[v] != gen or nd < dist[v]:
                    seen[v] = gen
                    dist[v] = nd
                    heappush(heap, (nd, v))

    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    in_dir = "/input"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    out = solve(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
