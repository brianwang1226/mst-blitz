"""Minimum Spanning Tree Blitz: fastest exact MST solver (Python 3.13, stdlib only).

Reads one graph from /input/<id>.in (the only file in /input) and writes the
total weight of a minimum spanning tree, or -1 when disconnected, to
/output/<id>.out. Kruskal + union-find; the parse runs through one C-level
iterator (bytes.split + map + zip) and the find is inlined with path halving.
Exact integers throughout: weights go to 2**62 - 1 and totals past 2**63,
so no floats anywhere.
"""

import os

_IN = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    in_dir = _IN
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # (u, v, w) triples from one C-level iterator, reordered to (w, u, v)
        # for the sort; the fastest of the parse variants tried locally.
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find(u) with path halving, inlined
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    out_dir = _OUT
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(str(ans).encode() + b"\n")


main()
