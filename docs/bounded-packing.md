# Packing lower bound

At a search state S, let r=19-|S|. Select pairwise disjoint bad-speed edges E_1,...,E_m, each disjoint from S. Any hitting-set extension must use at least m additional distinct vertices, since no vertex belongs to two selected edges. If m>r the branch is impossible. Greedy construction gives a valid lower bound even if it is not optimal. All other branching and dominance arguments are as in bounded-hitting.md. A timeout propagates as TIME_LIMIT, never PASS.

Reproduce: `g++ -O3 -std=c++17 scripts/bounded_packing.cpp -o /tmp/lrc && /tmp/lrc 55 120`.

An independently written C++ implementation of the same hitting-set method reproduced B=40, and passed B=50 and B=55. B=60 timed out after an eight-second budget. No proof-tree certificate or general finite reduction is asserted. See results/bounded-packing.json. The implementation uses 64-bit masks and accepts bounds 19 through 63.
