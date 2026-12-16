import os
from _heapq import heappush, heappop, heapify

# Multi-source Dijkstra over every map. Roads are packed into one int
# (v << 20 | w; w <= 1,000,000 < 2**20) in per-node adjacency lists, and
# heap entries are packed too (dist << 13 | node; node < 5000 < 8192).
# _heapq is the C module behind heapq, imported directly so the run does
# not pay to compile heapq.py.
def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(os.path.join(indir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        for u, v, w in zip(nums[pos:end:3], nums[pos + 1:end:3],
                           nums[pos + 2:end:3]):
            adj[u].append((v << 20) | w)
        pos = end
        dist = [1 << 62] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        # The first heap entry popped for a node carries its final
        # distance, so a seen flag replaces the stale-entry comparison.
        seen = bytearray(n)
        count = 0
        total = 0
        pop = heappop
        push = heappush
        while heap:
            packed = pop(heap)
            u = packed & 8191
            if seen[u]:
                continue
            seen[u] = 1
            d = packed >> 13
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(str(count) + " " + str(total))
    outname = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(outdir, outname), "w") as f:
        f.write("\n".join(out) + "\n")

main()
