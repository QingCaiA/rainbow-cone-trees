# Rainbow quota thresholds for 2-trees with and without a universal vertex

[中文成果说明](README.zh-CN.md) · [Paper in Chinese](PAPER.md) · [Theorem map](CLAIMS.md) · [Prior work](PRIORITY.md) · [Kernel log](verification/check.txt)

For a fixed 2-tree on at least three vertices, the rainbow quota threshold grows linearly in $k$ exactly when no vertex is adjacent to all others. A universal vertex forces a lower bound of order $k^{5/4}$. The tree left after removing that vertex determines a family for which this lower bound is sharp.

A subsequent study gives a full [classification of fixed 2-trees on at least five vertices](https://github.com/QingCaiA/rainbow-two-tree-orders).

For a fixed graph $H$ and a positive integer $k$, $g(H,k)$ is the least $N$ such that for **every** $n\ge N$ and every ordered $k$-tuple of nonnegative integers of sum $\binom n2$, there exists an edge-colouring of $K_n$ with exactly these multiplicities and no rainbow copy of $H$. If no $N$ qualifies, the threshold is infinite. Copies are subgraphs. All their specified edges have to be pairwise different in colour. See [Wu and Yan, Definition 1.3 and Question 1.5](https://arxiv.org/pdf/2309.05606v1#page=2) and [Yan's May 2023 seminar, slide 31](https://warwick.ac.uk/fac/sci/maths/people/staff/yan/distribution_of_colours_in_rainbow_h-free_colourings.pdf#page=31).

## Classification in this paper

Start with an edge and repeatedly join a new vertex to exactly the two endpoints of an existing edge. For 2-trees on at least five vertices use the following tests in order. A universal vertex is adjacent to every other vertex. Removing one gives a tree $T$. All degrees and paths in the last three rows refer to $T$.

| Test | Order | Formal result |
|---|---|---|
| No universal vertex | $\Theta_H(k)$ | [Equivalence](Rainbow/Classification.lean#L48) |
| $T$ is a star or a star with one edge subdivided once | $\Theta_H(k^{4/3})$ | [Earlier orders transferred to general labels](Rainbow/Reduction.lean#L79) |
| $T$ has a four-vertex path, and no edge of endpoint degrees at most two lies in every such path | $\Theta_H(k^{5/4})$ | [Matching bounds](Rainbow/Orders.lean#L27) |
| Remaining cases | $\Omega_H(k^{5/4})$ and $O(k^{4/3})$ | [Reduction](Rainbow/Reduction.lean#L97) |

In the last row, $T$ must be obtainable from a four-vertex path by adding leaves only at its ends. The [shape theorem](Rainbow/Shape.lean#L205) proves this restriction. The bounds here leave a gap for cones over paths on five and six vertices. The subsequent classification linked above gives order $\Theta(k^{4/3})$ for both.

![Examples after deleting the universal vertex. The seven-vertex path and the double star give the new order. The lower right panel illustrates the remaining family.](trees.svg)

Two explicit infinite families are [the cones over paths on at least seven vertices](Rainbow/Families.lean#L75) and [the cones over double stars with at least two leaves on each side](Rainbow/Families.lean#L117). The second family shows why the endpoint degrees matter. For either family and any fixed natural number $M$, eventually $Mk<g(H,k)$ and $M g(H,k)<k^{4/3}$. See [the separation theorem](Rainbow/Orders.lean#L67).

The single edge has infinite threshold. The triangle and diamond have order $\sqrt{k^3/\ln k}$, as in the [earlier small-tree results](https://github.com/QingCaiA/rainbow-triangle-trees/tree/154a10f63f0315b2ee85d79184d6afc6b8335e7e). The [earlier non-cone result](https://github.com/QingCaiA/rainbow-cone-obstruction/tree/e19cdb01e460b471b49c12adf6e275c7af6a5a81) supplies the linear upper bound. These results and the new examples give at least four growth orders. The general degeneracy-two question remains open.

## Why the exponent is five quarters

* **Lower bound.** Record how long an edge can keep growing triangles around the same apex while avoiding any bounded list of colours. Two observation vertices with different, sufficiently dispersed colours can see only a bounded number of common candidates at the relevant scale. [Packing disjoint sets of such candidates](Rainbow/Concentration.lean#L74) yields an upper bound for the mass of small colours if continued growth fails. One [integer vector](Rainbow/Classification.lean#L21) then forces all cones over trees within a fixed size budget.
* **Upper bound.** Place $3t^5$ vertices in $t^2$ ordered blocks, with $t^3$ left vertices and twice as many right vertices per block. Exact quota payments leave $t^8$ adjustable positions. The [construction](Rainbow/Layers.lean#L196) works at every sufficiently large order. In any rainbow cone, all three-edge paths of the base must share an edge with both endpoint degrees at most two, whenever such paths exist. See [the three placement cases](Rainbow/Restriction.lean).

## Verification

Use Git, Python 3.10+ and the Lean 4.19.0 release pinned in [lean-toolchain](lean-toolchain). Put the release tools on the search path. From the repository root, obtain the cached external packages once and run

```sh
lake exe cache get
python verify.py
```

With matching dependencies already built, use `python verify.py --packages PATH_TO_PACKAGES`. Add `--record` to replace the [recorded log](verification/check.txt) after a successful run. The [manifest](lake-manifest.json) fixes mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and eight further packages.

[verify.py](verify.py) checks dependency revisions and tracked changes, rebuilds local modules serially with warnings treated as errors in an empty output directory and checks that the inputs remain unchanged. [Audit.lean](Audit.lean) prints statements and axiom dependencies and performs the transitive audit. [Replay.lean](Replay.lean) rejects unsafe, partial and axiomatic project declarations, checks generated duplicates for identical types and proof terms, and replays the project in a fresh environment containing only external imports. Lean and the pinned external library builds are trusted. Mathlib itself is reused.

The [recorded run](verification/check.txt#L118) compiled 94 modules and listed 393 public proofs. The [axiom audit](verification/check.txt#L2331) found only `propext`, `Quot.sound` and `Classical.choice`. [Kernel replay](verification/check.txt#L2429) accepted 1,822 distinct declarations, including 1,430 theorem declarations. One generated equation theorem occurred twice with identical type and proof. Totals include inherited modules. See the printed [linear criterion](verification/check.txt#L2186), [matching bound](verification/check.txt#L1797) and [reduction](verification/check.txt#L2287).

For a separate illustration run `python examples.py` or `python examples.py 1 2 3 4 5 6`. The latter specifies the parents of base vertices 2 through 7. The apex is implicit. The [example output](verification/examples.txt) is for regression testing only. Lean does not import it.

QingCaiA · 13 December 2026. Research, proof engineering, verification, illustration and writing with OpenAI Codex. [Code under MIT](LICENSE), paper and documentation under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Credits and source versions](NOTICE.md). No claim of worldwide priority, first formalization or peer review.
