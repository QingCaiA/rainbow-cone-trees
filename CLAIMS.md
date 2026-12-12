# 定理、假设和证明对应表

[完整声明与公理](verification/check.txt) · [研究论文](PAPER.md) · [来源](NOTICE.md)

下表中省略的默认命名空间为 `Rainbow.Canopy`。每条链接指向实际源码。[Audit.lean](Audit.lean) 利用 `#check` 和 `#print axioms` 打印全部显式命名的公开定理与引理，随后检查项目全部声明。日志可按全名搜索。无渐近约束的“固定图”量词在 `∀ᶠ k in atTop` 外。

## 主声明

| 内容 | Lean 声明 | 实际范围 |
|---|---|---|
| 总归约 | [`reduction`](Rainbow/Reduction.lean#L97) | 对称、无自环、至少五点、从边开始的任意 2-树。无全邻点线性，或有全邻点且有区间界，并进一步分出短形、匹配新阶和未决形状 |
| 线性充要判据 | [`linear_iff`](Rainbow/Classification.lean#L48)、[`above_linear`](Rainbow/Classification.lean#L38) | 不要求顶点数至少五。`LinearOrderGrowth` 要求最终存在最小起点，并有 $k\le CN,N\le Ck$。有全邻点时任一合格起点都最终超过任给的固定线性倍数 |
| 下界与统一向量 | [`lower`](Rainbow/Root.lean#L225)、[`simultaneous_lower`](Rainbow/Classification.lean#L21) | 给定大小上限后，有常数 $L>0$。充分大的每个 $k$ 有 $n\ge k^{5/4}/L$ 和一份可实现的合法配额，其任意实现同时包含每个符合大小限制的有全邻点 2-树的彩虹副本 |
| 统一上界 | [`construct`](Rainbow/Layers.lean#L196)、[`simultaneous`](Rainbow/Orders.lean#L17) | $k\ge65536$，$n\ge3\cdot1024^2 k^{5/4}$。每份配额的一次实现同时排除所有通过 `Branching` 条件的彩虹锥 |
| 匹配阶 | [`matching`](Rainbow/Orders.lean#L27)、[`FiveFourths`](Rainbow/Orders.lean#L10) | 2-树、指定全邻点、底树通过 `Branching`。对最小合格起点给出 $k^{5/4}<LN$ 与 $N\le(3\cdot1024^2+1)k^{5/4}$ |
| 严格分离 | [`scales`](Rainbow/Orders.lean#L47)、[`gap`](Rainbow/Orders.lean#L67) | 每个固定自然数倍数 $M$，最终 $Mk<N$ 且 $MN<k^{4/3}$ |
| 全邻点一侧及剩余范围 | [`interval`](Rainbow/Classification.lean#L66)、[`classification`](Rainbow/Classification.lean#L110)、[`residual`](Rainbow/Classification.lean#L105) | 五点起在两幂次之间。若不取 $k^{5/4}$ 阶，则对每个全邻点满足 `Bottleneck`。没有给最后一个分支指定精确阶 |
| 具体图族 | [`long_path`](Rainbow/Families.lean#L75)、[`two_forks`](Rainbow/Families.lean#L93)、[`double_star`](Rainbow/Families.lean#L117)、[`fourth_order`](Rainbow/Families.lean#L135) | 长扇底树至少七点。双星底树两端各至少两片叶。参数任意固定。显式构造同时证明目标是 2-树 |
| 退化度 | [`degeneracy`](Rainbow/Families.lean#L10) | 所有至少三点的简单 2-树，`Graph.DegeneracyTwo` 同时要求上界和下界见证 |

## 证明链

| 论文部分 | 定义、引理和检查位置 |
|---|---|
| 原问题 | [`Graph.Copy` 和 `Graph.Universal`](Rainbow/Graph.lean#L17)、[`Matches`](Rainbow/Simultaneous.lean#L11)、[`TwoTree`](Rainbow/SmallTrees.lean#L15)。每条无向边在 `mass` 中计两次，排除对角项 |
| 重排与嵌入 | [`Apex`、`Grown`、`rooted`](Rainbow/Root.lean#L12)、[`Grown.constant`](Rainbow/Root.lean#L81)、[`embed` 和 `place`](Rainbow/Root.lean#L159)。重排等价保证归纳表示没有缩小适用的图类 |
| 失败秩和局部表 | [`Deep`、`Barrier`、`obstruction`](Rainbow/Depth.lean#L16)、[`local_bound`](Rainbow/Depth.lean#L65)、[`Light`、`two_views`](Rainbow/Depth.lean#L115)、[`one_view`](Rainbow/Depth.lean#L171) |
| 从局部到全局 | [`heavy`、`charge`](Rainbow/Concentration.lean#L18)、[`pack`](Rainbow/Concentration.lean#L74)、[`small_union`](Rainbow/Concentration.lean#L125)、[`mass_limit`](Rainbow/Concentration.lean#L164) |
| 坏图阶与合法配额 | [`rate`、`fourth`、`fan_distribute`](Rainbow/Quota.lean#L10)、[`integer_scale`](Rainbow/Quota.lean#L72)、[`forcing`](Rainbow/Quota.lean#L103) |
| 分块与逐色付款 | [`Tile`](Rainbow/Mosaic.lean#L11)、[`block`](Rainbow/Mosaic.lean#L49)、[`layout` 和 `account`](Rainbow/Mosaic.lean#L115)、[`suffix` 和 `outside`](Rainbow/Payment.lean#L24)、[`money` 和 `base`](Rainbow/Payment.lean#L93) |
| 扩展到任意更大图阶 | [`Layers` 及其保持性](Rainbow/Layers.lean#L12)、[`any_larger`、`order_base`、`parameter`](Rainbow/Layers.lean#L143) |
| 四点路径 | [`Four`、`Low`、`Scattered`、`Branching`](Rainbow/Paths.lean#L14)、[`pin`](Rainbow/Paths.lean#L60)、[`few_colours`](Rainbow/Paths.lean#L92)。`Scattered` 是不考虑端点度数的较窄情形 |
| 三种位置 | [`earlier`](Rainbow/Restriction.lean#L41)、[`left_apex`](Rainbow/Restriction.lean#L75)、[`right_apex`](Rainbow/Restriction.lean#L136)、[`impossible`、`obstruction_free`](Rainbow/Restriction.lean#L186) |
| 形状与短图族 | [`StarBase`、`TurnBase` 和 `Handle`](Rainbow/Shape.lean#L23)、[`tip`、`span` 和 `leaf_end`](Rainbow/Shape.lean#L116)、[`reduce_shape`](Rainbow/Shape.lean#L205)、[`short_plan` 和 `short_order`](Rainbow/Reduction.lean#L42) |

## 继承边界

* [`Cone.tree_linear`](Rainbow/Noncone.lean#L30) 及 [`Cone.noncone`](Rainbow/Forcing.lean#L106) 是已知的无全邻点方向。新下界给出充要性。
* [`Gem.tree_bound`](Rainbow/Results.lean#L57) 是五点起的原有上界。[`Gluing.simultaneous`](Rainbow/Criterion.lean#L53) 是已有的粘合下界。`short_order` 是为统一归约所做的转接。
* [`Book.one_page`](Rainbow/Transition.lean#L9)、[`Book.diamond`](Rainbow/Diamond.lean#L59)、[`Book.books`](Rainbow/BookUpper.lean#L109) 和 [`Book.separation`](Rainbow/Transition.lean#L49) 是三角形、菱形、大书及其分离的既有结果。单边见 [`edge_infinite`](Rainbow/SmallTrees.lean#L319)，小图同构分类见 [`small_isos`](Rainbow/SmallTrees.lean#L170)。[`small_threshold`](Rainbow/SmallTrees.lean#L339) 的五点部分有宝石图估计作为显式前提，完整的小图先例见[原公开版](https://github.com/QingCaiA/rainbow-triangle-trees/tree/154a10f63f0315b2ee85d79184d6afc6b8335e7e)。
* [`Book.both`](Rainbow/Spines.lean#L103)、[`Book.pay`](Rainbow/Payments.lean)、[`Rectangle.fill`](Rainbow/Rectangle.lean) 和多项计数事实直接复用。总审计数字同时包含这些继承声明。
