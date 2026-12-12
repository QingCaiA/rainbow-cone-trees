# 查新报告与优先权边界

核对日期为 2026 年 12 月 13 日，北京时间。查新按[定理索引](CLAIMS.md)逐项进行，区分问题的公开时间、数学结果、证明方法和机器形式化。对同一逐色配额参数，未检出更早给出本文全邻点一侧统一下界、一般 2-树线性充要判据、四点路径公共边上界或两个 $5/4$ 阶族的公开证明。未检出不能认证首创、独立发现或首次形式化。本文未经同行评审。

## 1　问题何时公开

* [Gyárfás、Pálvölgyi、Patkós、Wales](https://arxiv.org/abs/1903.04380) 于 2019-03-11 提交，2019-07-26 修订至第四版。研究任意给定色数分布的无彩虹三角形实现。[Feffer、Fu、Yan](https://arxiv.org/abs/1910.13623) 于 2019-10-30 提交，2020-08-22 修订，改进相关界。[Yan 单独署名的预印本](https://arxiv.org/abs/2303.10748)于 2023-03-19 提交，2023-09-12 撤回。
* 检索范围内最早明确询问全部退化度二图增长阶的材料是 [Jun Yan 在 Warwick 的讲义](https://warwick.ac.uk/fac/sci/maths/people/staff/yan/distribution_of_colours_in_rainbow_h-free_colourings.pdf#page=31)。封面报告日期为 2023-05-19，初次上传日期未核实。第 3–4 页从连通目标出发，第 31 页列出一般退化度二问题。未找到早期单独提出此处全邻点判据或 $5/4$ 指数的文本。
* [Zhuo Wu 与 Jun Yan，arXiv:2309.05606v1](https://arxiv.org/abs/2309.05606)，2023-09-11。[第 2 页](https://arxiv.org/pdf/2309.05606v1#page=2)定义 1.3 对每个 $n\ge N$ 和每个总和为 $\binom n2$ 的非负整数向量要求至少一个满足的染色，取最小 $N$，无合格起点时取无穷。问题 1.5 询问有限性和增长阶。定理 1.9 对退化度二只给出 $\Omega_H(k)$ 与 $O(\sqrt{k^3/\ln k})$ 的夹界。引理 1.4 的方向是若 $H_1$ 是 $H_2$ 的子图，则 $g(H_2,k)\le g(H_1,k)$。因此仅在目标里发现一本书、一个风车或一条短扇，不能据此得到大目标的下界。

## 2　直接先例与本次差异

对同一作者的公开研究按 GitHub 返回的主分支提交核对，日期按北京时间，链接指向本次比较时的固定版本。

| 公开日期及来源 | 可沿用的结论和方法 | 与本次结论的关系 |
|---|---|---|
| 12 月 12 日 [圈与伪森林](https://github.com/QingCaiA/rainbow-cycle-budgets/tree/f1f600d2068642ab07b578e3c26c176befe33749) | 固定有环伪森林的三角形阶，嵌入时避开已用色和顶点 | 多个三角形共边超出伪森林 |
| 12 月 12 日 [早期风车](https://github.com/QingCaiA/rainbow-windmill-budgets/tree/45f0090aa2c9331c2f289942dd245c82855d8043)与[一般风车](https://github.com/QingCaiA/rainbow-friendship-order/tree/706e1e1bccb0d3ab5ae3b02979e114d9d438e67c) | 两叶到一般固定叶数的风车都有三角形阶 | 风车删去中心得到匹配。本文扇图删去中心得到路径 |
| 12 月 12 日 [退化度二分离](https://github.com/QingCaiA/rainbow-degeneracy-two/tree/a07deded2c46a91e369bf4df8b7b286421236b9c)和[割分障碍](https://github.com/QingCaiA/split-obstructions/tree/dba6fbaf930cb03f786b8169257bb1891f3916f7) | 缺少 `Split` 时为线性阶，九点最小障碍与无限极小障碍 | 本文没有用其逆命题 |
| 12 月 13 日 [书图](https://github.com/QingCaiA/rainbow-book-quotas/tree/63770dba3aa99f14d206d3d3ae99503dfb4b5ed1) | 两页菱形为三角形阶，至少三页为 $k^{4/3}$ 阶。双端短表计数、整额分配、二选一矩形与成对位置 | 是底树为星的直接先例。计数和配额分配都有实际代码复用 |
| 12 月 13 日 [五点 2-树](https://github.com/QingCaiA/rainbow-triangle-trees/tree/154a10f63f0315b2ee85d79184d6afc6b8335e7e) | 五点宝石图的匹配阶，至少五点 2-树共用的 $O(k^{4/3})$ 上界，局部色数限制 | 宝石图等于 $K_1\vee P_4$。本文对长扇证明更小的匹配阶，原上界仍用于剩余区间 |
| 12 月 13 日 [仙人掌图](https://github.com/QingCaiA/rainbow-cactus-order/tree/6e25c994b5a5d3b9dc554a45c0556e3dd7b4a233) | 多个圈共点和部分树状拼接的三角形阶，三角形链的改进上界 | 仙人掌各圈不共边。此处每次粘合都共边 |
| 12 月 13 日 [配额分离](https://github.com/QingCaiA/rainbow-quota-separations/tree/6eb414e5caa0d1c5fb2df77e5ce1b7cbe0cc10ae) | `OrderedSplit` 障碍，满足原划分的线性族，书图外接树枝 | 仅附叶不要求新顶点同时有两个向后邻点。该作也已排除了旧划分的逆推 |
| 12 月 13 日 [书图粘合](https://github.com/QingCaiA/rainbow-book-gluing/tree/25b90c5021e0eb97e23fdc9f39512eaf35f11d05) | 变宽双端关联表，共同页、换书脊以及一次侧边扩张。等页的共点多本书已分类 | [`Plan`](https://github.com/QingCaiA/rainbow-book-gluing/blob/25b90c5021e0eb97e23fdc9f39512eaf35f11d05/Rainbow/Plan.lean) 的普通模式从同一个根开多条书脊，转向模式先形成一个带标记的菱形，之后只能在已标记书脊上放页。本文对短形直接复用。任意深度沿同一全邻点继续生长需要新的下界 |
| 12 月 13 日 [完全二部图配额](https://github.com/QingCaiA/rainbow-biclique-quotas/tree/29be077db100d260a7fe0ee16b21e1c094341501) | 公共端点不相邻的 $K_{2,t}$ 在第三、第四条二边路径间变阶 | 补上公共端点边得到书图，两者不能混为一个阈值 |
| 12 月 13 日 [全邻点障碍](https://github.com/QingCaiA/rainbow-cone-obstruction/tree/e19cdb01e460b471b49c12adf6e275c7af6a5a81) | 当彩虹子图边数达到 $2m-3$ 时必须有全邻点的实现，无全邻点的 2-树为线性阶。还排除了有序划分的逆推 | 这是线性分界的一个方向，本文复用。[`tree_linear`](Rainbow/Noncone.lean#L30) 未被当作新结果。本次贡献是覆盖有全邻点的统一强迫界及所得充要判据 |

## 3　逐项查新

**统一下界与线性分界。** 查询了 apex、cone over a tree、universal vertex、join of a vertex and a tree、treewidth two、maximal series-parallel graph、2-tree、triangulated graph、退化度二、全邻点、锥图和逐色配额，分别配合 prescribed edge multiplicities、class sizes、distribution sequences、colour histogram、rainbow forbidden subgraphs 及英美两种拼写。最接近的是上表最后一项和书图粘合。未发现先前结果同时给出任意深度、固定预算、先选向量后选目标的强迫定理。由两侧界导出充要性是直接推论。

**下界方法。** 深度递归和有限禁色的贪心扩张有通常的组合论背景。双端短表计数直接沿用书图。新增的是用失败秩同时处理两个观察点，消去单侧退化等式，再对不交组的并重新计算轻重色度。这一步只需全局色量上限，产生 $t^5,t^4,t^6$ 这组点数和配额规模。未发现相同条件下已有的等价质量估计。本文不主张递归、分组或按频率计数这些一般方法是新发明。

**结构上界与归约。** 对照了逐行两色分配、成对位置、局部色数限制和有序主色构造。新增的是有序多块中左点的内外主色联动、同块右团单色、独立的剩余矩形，以及从该实现推出所有底树四点路径共用一条两端度数均至多二的边。也检索了 P4 transversal、edge deletion to star forest、double star、double broom、caterpillar。普通树的路径与叶子分解用于把条件写成易检查的形状，本文不主张独立的树结构优先权。

**匹配阶和例族。** 检索数值 $5/4$、$1.25$、$k^{5/4}$、four-thirds、fan graph、cone over a path、cone over a double star、path square、fan、book 及相应中文。没有检出同一配额阈值下更早的匹配阶。已知宝石图及一次细分星有 $4/3$ 阶，文中明确标为先例。本文的扇图采用 $K_1\vee P_n$，排除了名称相近的友谊图、扇形匹配和轮图混淆。

## 4　其他可能相关的模型

* [Hou、Xiong，2026-05-31](https://arxiv.org/abs/2606.00976) 的扇图、轮图结果考察正常边染色中可有多少条边。[Araújo 等，2022-01-13](https://arxiv.org/abs/2201.05106) 研究正常边染色下随机图的反拉姆齐阈值。本文固定完整宿主并允许同点重色。
* [Maezawa、Saito，2025-02-02](https://arxiv.org/abs/2502.00667) 与 [Maezawa，2026-01-09](https://arxiv.org/abs/2601.05497) 研究禁彩虹子图间的逻辑蕴含。这类结果若方向匹配，可能传递部分界。本文未找到能推出所需匹配阶的一组蕴含。本文允许色号有零配额，不能直接假设每个染色用了很多种颜色。
* [Kim 等，2018-05-22](https://arxiv.org/abs/1805.08424) 要求局部或全局有界的染色。[Aigner-Horev 等，2021-05-18](https://arxiv.org/abs/2105.08315) 采用独立均匀的随机边色。[Lo 等，2025-11-16](https://arxiv.org/abs/2511.12505) 研究不含同色二匹配的星染色。这些条件均不能替代对给定配额的所有实现做下界证明。
* [Zou 等，2018-02-14](https://arxiv.org/abs/1802.04930) 强迫彩虹三角形或单色书图。[Lu 等，2025-07-17](https://arxiv.org/abs/2507.13165) 与 [Bal、Cutler，2026-11-19](https://arxiv.org/abs/2611.26748) 分别考察反拉姆齐色数与局部色数约束下的极值。指定色数与逐项指定每色的边数有不同的量词。

## 5　已有形式化、引用与检索局限

实际读取 Google DeepMind [formal-papers-2023，固定提交 07aeb630](https://github.com/google-deepmind/formal-papers-2023/tree/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606)。核对 [Defs](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606/Papers/arxiv_2309_05606/Defs.lean) 中 `RealizesAllDistributions` 和扩展自然数下确界 `rainbowColorThreshold`、[Triangle](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606/Papers/arxiv_2309_05606/Triangle.lean) 的 `degen2_bounds` 与 [DegeneracyTwo](https://github.com/google-deepmind/formal-papers-2023/blob/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606/Papers/arxiv_2309_05606/DegeneracyTwo.lean) 的 `degen2_threshold_upper`。前作已形式化原问题与一般界。本文沿用本系列有限集上的 `IsLeast` 版本，未导入上述项目源码，也没有声称两套代码间有机器检查过的转换器。

GitHub 官方代码检索对 `"rainbowColorThreshold" extension:lean` 和 `"rainbow H-free" extension:lean` 分别返回 5、6 个文件，均在上述库。`"rainbow" "5/4" "degeneracy" extension:lean` 唯一命中为[矩阵问题中的 rainbow triples](https://github.com/GrigoryEvko/gtz/blob/master/Gtz/Quantitative/CriticalQuadric.lean)。与 `TwoTree`、`threshold`、`cubeScale`、`fan`、`cone` 组合的 Lean 查询没有检出本题证明。`"rainbow H-free"` 配 Rocq 或 Isabelle 后缀、`"colour distribution sequence" "rainbow"` 配 TeX 后缀均未命中。宽泛 TeX 查询 `"prescribed" "rainbow" "degeneracy"` 命中六份文件，检查标题和上下文后未见本题。部分请求曾被限流，重试后取得上述结果。索引延迟显著，故同期同系列的公开版本另外按提交核对。

使用网页、arXiv 全文检索、作者页面线索、GitHub 与引文库。[OpenAlex 的原稿记录](https://openalex.org/W4386655748)在查询时显示引用数零，但其引用明细接口、[2019 年原始工作](https://openalex.org/W2921953080)及[后续改进](https://openalex.org/W3034771006)的引用列表和 Semantic Scholar 原稿接口返回 HTTP 429。无法据此断言实际无人引用。本次查新无法排除其他术语、付费全文、刚上线的成果、尚未进入索引的文件、学位论文及私人交流。Lean 内核核验仅对应所列声明和证明。

文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，署名与来源见 [NOTICE](NOTICE.md)。
