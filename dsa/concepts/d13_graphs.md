# D13: Graphs

A graph is a set of **vertices** joined by **edges**. Edges may be directed or undirected, and
weighted or not. A **tree** is a connected undirected graph without cycles.

| Question | Tool |
| --- | --- |
| Reachability, components | DFS or BFS |
| Fewest edges | BFS |
| Weights 0 or 1 | 0-1 BFS |
| Non-negative weights | Dijkstra |
| Negative weights | Bellman-Ford |
| All pairs, small graph | Floyd-Warshall |
| Dependencies | Topological sort |
| Connectivity while adding edges | Disjoint set |
| Cheapest way to connect all | Prim or Kruskal |

## D13.L01: Representations

**Idea.** Lists cost O(V + E) space; a matrix costs O(V²) but checks an edge in O(1).
**Example.** `{0: [1], 1: [0], 2: []}` has an isolated vertex 2.
**Limitations.** Every neighbour in this bank must also be a key.

## D13.L02: DFS and BFS

**Idea.** A visited set plus a stack (DFS) or a queue (BFS). **Complexity.** O(V + E).
**Limitations.** BFS distances count edges; recursion depth limits recursive DFS.

## D13.L03: Multi-source and 0-1 BFS

**Idea.** Seed many sources; or push free edges to the front of a deque.
**Complexity.** O(V + E). **Limitations.** Only weights 0 and 1.

## D13.L04: Shortest paths

**Idea.** All three relax edges; they differ in the order.
**Complexity.** O((V+E) log V), O(VE), O(V³). **Limitations.** Dijkstra is wrong with negative
edges; no shortest path exists through a negative cycle.

## D13.L05: Disjoint set

**Idea.** Parent trees with path compression and union by size.
**Complexity.** Amortized O(α(n)). **Limitations.** No edge deletion and no paths.

## D13.L06: Minimum spanning tree

**Idea.** The lightest edge across a cut is safe. **Complexity.** O(E log E).
**Limitations.** Undirected only; a disconnected graph has a forest, not a tree.

## D13.L07: State-space search

**Idea.** Vertices are states generated on demand. **Example.** Sliding a tile is an edge.
**Complexity.** Proportional to the states explored.
**Limitations.** State counts grow explosively; larger puzzles need heuristics (A*).

## D13.L08: Topological sort

**Idea.** Repeatedly take a vertex with no unmet dependency. **Complexity.** O(V + E), or with
a heap O((V + E) log V). **Limitations.** Only acyclic graphs have an order.

## D13.L09: DAG paths

**Idea.** Sweep in topological order. **Complexity.** O(V + E).
**Limitations.** Requires acyclicity; path counts can grow exponentially large.

## D13.Q01: Cycle in an undirected graph

A seen neighbour that is not the parent. O(V + E). Assumes no parallel edges.

## D13.Q02: Count islands

Components of a grid, with an explicit stack. O(cells). Four directions only.

## D13.Q03: Clone a graph

A map from original to copy. O(V + E). Copies only what is reachable from the given node.

## D13.Q04: Bipartite check

Two-colouring. O(V + E). Fails exactly on odd cycles.

## D13.Q05: Course prerequisites

Directed cycle detection with Kahn. O(V + E). Says whether, not which order.

## D13.Q06: Flood fill

Region search on a copy. O(cells). Watch the same-colour case.

## D13.Q07: Keys and rooms

Directed reachability. O(V + E).

## D13.Q08: Network delay

Maximum of the Dijkstra distances. O((V+E) log V). Non-negative delays only.

## D13.Q09: Evaluate ratios

Product along a path, reciprocal on the reverse edge. O(V + E) per query. Floating point.

## D13.Q10: Eventual safe vertices

Peel from the sinks using out-degrees. O(V + E).

## D13.Q11: Cheapest fare with stops

Bounded Bellman-Ford. O(k·E). The previous round's table must be frozen.

## D13.Q12: Count provinces

Components from a matrix. O(n²).

## D13.Q13: Path exists

One search. O(V + E). Use a disjoint set for many queries.

## D13.Q14: Spread simulation

Multi-source BFS by levels. O(cells).

## D13.Q15: Reverse tree edges

Count edges pointing away from the root. O(V). Valid only for trees.
