# HANDOFF — 32 Road Networks: Fastest Python Shortest Paths

- Slug: `u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5`
- Prize $2 free micro. Closes 2026-12-20T01:00Z (08:00 WIB). Blind
  fastest scoring; per-test cap 0.75 s wall incl. Python start.
- Status: BUILT + PUSHED, submit-ready. Parent does bundle/check/submit.
  Builder session: 57ee009d-fd04-4bf1-b22e-ee04ddf4d01b (usage rows still
  need attaching by parent).

## Entry
main.py stdlib-only: parse all ints via map(int, data.split()), one
multi-source Dijkstra per map, roads packed v<<20|w in adjacency lists
built from strided slices, heap entries packed dist<<13|node, C _heapq
imported directly (no heapq.py compile), seen-flag stale check, early
stop when all nodes settled. Reads sole /input file
(MAKEFUN_INPUT_DIR fallback), writes .out.

## Tests (local python3.12 -P -s; grader 3.13)
- All 3 kit examples byte-exact: ex1-brief, ex2-edges, p1-practice OK.
- Differential vs Bellman-Ford on 32 random maps (n up to 300, zero and
  1,000,000 weights, parallel/self roads, unreachable parts): exact match.

## Timing (local process CPU; wall here is throttled, grader differs)
- p1-practice: parse ~19 ms + build/Dijkstra ~28 ms in-process.
- Synthetic worst shapes: largest map + near-largest (49k roads) ~72 ms;
  80k roads ~108 ms; dense 3x25k roads on <=300 nodes ~54 ms — all far
  under the 0.75 s cap.
- Build variants measured: zip-of-strided-slices fastest (median ~28 ms
  vs ~35-36 ms index/while loops on p1); seen-flag revision kept.

## Mock-judge
Blind timing, no live times visible. Bar from RULES: reference 0.15-0.25 s
slower run per hidden test on graders, 1.45 s CPU net over 14 tests
(~104 ms/test); flat-array packed-heap variant was the fastest named
alternative (0.17 s max wall on test machine). Ours matches that design
and adds the _heapq direct import (RULES prices heapq.py compile at
~0.01 s/test) plus seen-flag/early-stop. Prize zone plausible but not
guaranteed among ~465+ subs; entry is free and correct, so submit-ready
per standing approval.
