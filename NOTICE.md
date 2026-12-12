# Credits and licensing

QingCaiA, *A fourth scale for rainbow quotas on 2-trees*, 13 December 2026. [Project](https://github.com/QingCaiA/rainbow-cone-trees). OpenAI Codex contributed to research, mathematical arguments, Lean formalization, verification, the prior-work search, the figure and writing. This work has not been independently peer reviewed.

* Copyright © 2026 QingCaiA. Code, build files and verification programs are distributed under the [MIT License](LICENSE).
* The paper, figure, README files, theorem map, prior-work report and explanatory text are distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Please credit QingCaiA, link the licence and indicate changes.

## Source provenance

All included prior source files are from MIT-licensed public repositories by QingCaiA. Their common copyright and permission notice is retained in [LICENSE](LICENSE). No external package cache or other project history is included.

1. [rainbow-book-gluing at 25b90c5](https://github.com/QingCaiA/rainbow-book-gluing/tree/25b90c5021e0eb97e23fdc9f39512eaf35f11d05) supplies 69 unchanged Lean modules under `Rainbow`. This includes the book and small-tree library, the variable-width estimates, `Supply`, `Pivot`, `Plan` and `Criterion`. The build configuration, pinned toolchain, dependency manifest, Git rules, `verify.py` and `Replay.lean` are retained. The root imports and audit inventory have been updated. Its [notice](https://github.com/QingCaiA/rainbow-book-gluing/blob/25b90c5021e0eb97e23fdc9f39512eaf35f11d05/NOTICE.md) traces the earlier [triangle-tree](https://github.com/QingCaiA/rainbow-triangle-trees/tree/154a10f63f0315b2ee85d79184d6afc6b8335e7e), [book](https://github.com/QingCaiA/rainbow-book-quotas/tree/63770dba3aa99f14d206d3d3ae99503dfb4b5ed1) and cycle libraries.
2. [rainbow-cone-obstruction at e19cdb0](https://github.com/QingCaiA/rainbow-cone-obstruction/tree/e19cdb01e460b471b49c12adf6e275c7af6a5a81) supplies nine unchanged modules, `Criteria`, `Forcing`, `LinearLower`, `Nested`, `Ordered`, `PaintRows`, `RowShares`, `Saturation` and `Unequal`. `Noncone` contains the first two theorems from its `Trees` module with reduced imports and an edited header. The [notice](https://github.com/QingCaiA/rainbow-cone-obstruction/blob/e19cdb01e460b471b49c12adf6e275c7af6a5a81/NOTICE.md) also identifies the [quota separations](https://github.com/QingCaiA/rainbow-quota-separations/tree/6eb414e5caa0d1c5fb2df77e5ce1b7cbe0cc10ae) contributions.

The 14 new or adapted proof modules are `Depth`, `Concentration`, `Quota`, `Root`, `Mosaic`, `Payment`, `Layers`, `Paths`, `Restriction`, `Orders`, `Classification`, `Shape`, `Reduction` and `Families`. `Quota` includes the integer distribution lemma from `FanBudget`. `Layers` adapts the relabelling and vertex addition code of `ExtendThin`. Other arguments build on the two-sided list, payment, row pairing and threshold proof methods of the cited sources. [CLAIMS.md](CLAIMS.md) distinguishes new results from reused bounds.

## External dependencies

The [Lake manifest](lake-manifest.json) pins the nine packages. Lean 4.19.0 and package build artifacts are supplied separately under their own licences. Mathlib, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq and batteries use Apache-2.0. Cli uses MIT. The [Google DeepMind formalization](https://github.com/google-deepmind/formal-papers-2023/tree/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606) is cited for comparison only. No part of that code is included.
