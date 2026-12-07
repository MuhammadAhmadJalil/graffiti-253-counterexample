# A counterexample to Graffiti.pc Conjecture 253

A connected simple graph on 36 vertices and 69 edges has girth five, a unique degree mode of seven, and total domination number exactly seven. This contradicts Graffiti.pc Conjecture 253, which predicts a lower bound of eight.

## Source and scope

Ermelinda DeLaViña, *Written on the Wall II — Conjectures of Graffiti.pc*, Conjecture 253, announced 23 February 2007. [Official catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html) · [PDF, p. 147](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=147).

For a graph $G$, let $N(v)$ denote the open neighborhood of $v$. A total dominating set is a subset $D$ of vertices with $N(v)\cap D\ne\varnothing$ for every vertex $v$, including members of $D$. Its minimum possible size is $\gamma_t(G)$. Let $\operatorname{mode}_{\min}(G)$ be the smallest degree among those occurring with maximum frequency.

Conjecture 253 asserts that every simple connected graph of girth at least five satisfies

$$\gamma_t(G)\ge 1+\operatorname{mode}_{\min}(G).$$

The catalogue lists the conjecture as open and notes that Desormeaux and Henning proved the inequality for girth at least seven. The construction here has girth exactly five and does not contradict their restricted theorem.

## The graph

![The counterexample, with the dominating set in blue and the lower-bound witness in orange](graph.svg)

The vertex set is $\{0,1,\dots,35\}$. The following table lists the larger neighbors of each vertex with at least one such neighbor. Every edge occurs exactly once. All omitted rows are empty.

| Vertex | Larger neighbors |
|---:|---|
| 0 | 1, 7, 9, 12, 15, 19, 20 |
| 1 | 8, 10, 11, 13, 16, 21 |
| 2 | 3, 7, 8, 14, 17, 22, 23 |
| 3 | 9, 10, 18, 24, 25, 26 |
| 4 | 5, 11, 27, 28, 29, 30, 31 |
| 5 | 6, 12, 13, 14, 32, 33 |
| 6 | 15, 16, 17, 18, 34, 35 |
| 7 | 30, 32, 35 |
| 10 | 31, 33, 35 |
| 11 | 17 |
| 15 | 22, 31 |
| 16 | 23, 25, 30 |
| 18 | 20, 21 |
| 20 | 23, 27, 33 |
| 21 | 22, 29, 32 |
| 22 | 27 |
| 25 | 27, 32 |
| 27 | 35 |

The same edge list and certificates are provided in `graph.json`; `graph.g6` provides a graph6 encoding in vertex order 0 through 35.

## Verification of the hypotheses

The graph is simple: its edges have distinct endpoints and no unordered pair is repeated. It is connected, as a breadth-first search from vertex 0 reaches all 36 vertices. The following finite checks can be reproduced using the explicit edge list:

- For every adjacent pair $u,v$, $N(u)\cap N(v)=\varnothing$, ruling out triangles.
- For every pair of distinct vertices $u,v$, $|N(u)\cap N(v)|\le1$, ruling out 4-cycles.
- The sequence $0,20,27,35,7,0$ is a cycle of length five.

Consequently the graph has girth exactly five. The included standalone verifier checks all 69 edges and all 630 unordered pairs of distinct vertices, as well as connectivity.

### Degree distribution

| Degree | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frequency | 5 | 6 | 6 | 6 | 6 | 0 | 7 |

Thus the unique degree mode is seven, and $\operatorname{mode}_{\min}(G)=7$. The degree sum is 138, agreeing with the 69 edges.

## Exact total domination number

### Upper bound

Let $D=\{0,1,2,3,4,5,6\}$. The seven open neighborhoods are

| Vertex | Open neighborhood |
|---:|---|
| 0 | 1, 7, 9, 12, 15, 19, 20 |
| 1 | 0, 8, 10, 11, 13, 16, 21 |
| 2 | 3, 7, 8, 14, 17, 22, 23 |
| 3 | 2, 9, 10, 18, 24, 25, 26 |
| 4 | 5, 11, 27, 28, 29, 30, 31 |
| 5 | 4, 6, 12, 13, 14, 32, 33 |
| 6 | 5, 15, 16, 17, 18, 34, 35 |

Their union is the full vertex set. Hence $D$ is a total dominating set, so $\gamma_t(G)\le7$. This is already sufficient to refute the conjecture.

### Lower bound

For any set $W$ of vertices with pairwise disjoint, nonempty open neighborhoods, every total dominating set intersects each $N(w)$ for $w\in W$. These intersections require distinct vertices, so $\gamma_t(G)\ge |W|$. This is the standard open-neighborhood packing bound.

Choose $W=\{19,24,28,34,23,32,21\}$. From the edge list,

| Witness vertex | Open neighborhood |
|---:|---|
| 19 | 0 |
| 24 | 3 |
| 28 | 4 |
| 34 | 6 |
| 23 | 2, 16, 20 |
| 32 | 5, 7, 21, 25 |
| 21 | 1, 18, 22, 29, 32 |

All seven sets are nonempty and pairwise disjoint. Therefore $\gamma_t(G)\ge7$. Combined with the upper bound, this proves $\gamma_t(G)=7$ exactly. The lower bound uses a short combinatorial certificate rather than an exhaustive search of dominating subsets.

## Conclusion

$$\gamma_t(G)=7<8=1+\operatorname{mode}_{\min}(G).$$

All of the original hypotheses hold, and the conclusion fails. Thus Graffiti.pc Conjecture 253 is false. This example attains equality in the related inequality without the additional one; it does not disprove Conjecture 252 or establish a replacement bound for all graphs. No claim of minimum counterexample order is made.

## Reproduce

Python 3, standard library only. From the repository directory:

```sh
python verify.py
```

The program reads the explicit graph, checks simplicity and connectivity, excludes all triangles and 4-cycles, verifies the exhibited 5-cycle, computes the degree mode, verifies the total dominating set and checks the seven disjoint neighborhoods. It fails explicitly if any condition is violated.

## Files

- `README.md` — statement, explicit graph, proof and references.
- `verify.py` — standalone certificate verifier.
- `graph.json` — vertices, edges and witnesses.
- `graph.g6` — graph6 encoding for use with graph theory software.
- `graph.svg` — labeled visualization (blue: dominating set; orange: packing witness).
- `verification.txt` — recorded output from the verifier.
- `LICENSE` — MIT license for repository materials.

## References and status

1. E. DeLaViña, *Written on the Wall II — Conjectures of Graffiti.pc*, Conjecture 253. [Catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html).
2. W. J. Desormeaux and M. A. Henning, *Lower bounds on the total domination number of a graph*, Journal of Combinatorial Optimization 31 (2016). [DOI: 10.1007/s10878-014-9708-2](https://doi.org/10.1007/s10878-014-9708-2).

Documented 7 December 2026. A targeted search found no earlier explicit disproof of Conjecture 253; publication priority remains unverified. This is a reproducible research note and has not undergone formal peer review. The catalogue's status and restricted result were checked against its indexed text; direct PDF rendering was unavailable.
