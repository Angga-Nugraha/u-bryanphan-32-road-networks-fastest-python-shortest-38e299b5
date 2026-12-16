# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Angga-Nugraha/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Angga-Nugraha/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun micro bounty: for each of up to 32 directed
road maps, print the number of nodes reachable from the dispatch hubs
and the sum of their shortest distances, as fast as possible in
Python 3.13 (standard library only).

## Approach

- Reads the sole file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes
  the matching `.out` file in `/output` (or `$MAKEFUN_OUTPUT_DIR`).
- All integers are parsed at once with `map(int, data.split())`.
- One multi-source Dijkstra per map from all hubs at once. Roads are
  packed into single ints (`v << 20 | w`) in per-node adjacency lists
  built from strided slices; heap entries are packed too
  (`dist << 13 | node`).
- The heap is `_heapq`, the C module behind `heapq`, imported directly
  so each run does not pay to compile `heapq.py`. A seen flag replaces
  the stale-entry comparison, and the search stops once every node is
  settled.

## Run

```sh
python3 -P -s main.py
```
