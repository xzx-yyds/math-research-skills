# 公开签名与适用范围

依据为 `singular-perturbation-framework` 的固定提交 `b79da95923dfb6b421d608b4cbe2fda63ef417d5`。下列是声明与数学记号的对照，不是对该版本的重新编译或证明审核。区间和符号沿用[入口](../SKILL.md)。

## 1. 区间与正则性

在 `M7a1D` 中，[Domain1D](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/Core.lean#L18-L29) 自带端点严格有序。左右区间还要验证 `L.b = R.a`。

[SpaceJet2On 与 StrongSpaceC2On](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/Core.lean#L206-L237) 有不同要求：前者给开区间内函数及其一阶导数的逐点导数，两端只要求函数在本区间内的一阶导数；后者在闭区间内给出两级导数，且二阶导数连续。两侧各自的端点导数不是把拼接函数在整个区间求导。

## 2. 从分侧 Dirichlet 问题到传输解

- [DriftDirichlet.lean，298–324](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L298-L324)：`M7a1D.elliptic_1d_drift_linear_exists_unique` 的显式前提依次为 `hν ha hb hb₀ hg`，即扩散正、漂移在闭侧 `ContDiffOn ℝ 1`、反应连续且非负、源项连续。任意两端实值，得到 `IsDriftLinearDirichlet` 和闭侧 `EqOn` 唯一性。单独的 `IsDriftLinearDirichlet.eqOn` 对已有解只列扩散正、漂移连续、反应非负，不能据此放宽存在性条件。
- [DriftTransmission.lean，19–42](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftTransmission.lean#L19-L42)：`M7a1D.driftFluxJumpResidual κL κR J dL dR` 是 $\kappa_R d_R-\kappa_L d_L-J$。`DriftTransmissionSolution L R νL νR κL κR jump gL gR aL aR bL bR fL fR uL uR` 中，`jump` 是 $J$，实数 `gL gR` 是外端值 $A,B$，函数 `fL fR` 才是入口中的源项 $g_L,g_R$。结构记录两套 `StrongSpaceC2On`、外端值、等迹、零跳量残差与开侧方程；邻接、系数条件另由定理要求。
- [同文件，76–152](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftTransmission.lean#L76-L152)：`M7a1D.elliptic_1d_drift_transmission_exists_unique` 显式前提依次为 `_adjacent hνL hνR hκL hκR haL haR hbL hbR hbL₀ hbR₀ hfL hfR`。除邻接及两权重正外，各侧条件如上。结论为存在函数对，满足 `Nonempty (DriftTransmissionSolution …)`，且任一满足同数据的函数对与其分别在 `L.closed`、`R.closed` 上 `EqOn`。第 91–121 行给出四次分侧求解、两端 Hopf 符号与 `num / den`；第 131–152 行处理残差和唯一性。

[分侧指数变换](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L29-L45)取 $v=e^P u$ 时，一阶导数为 $e^P(u'+P'u)$；[该文件中选取的原函数](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L69-L80)满足 $P'=a/(2\nu)$。不同侧的积分起点和系数可以不同。界面处 $v_i=e^{P_i}p$，应匹配 $e^{-P_i}v_i$ 以及 $\kappa_i e^{-P_i}(v_i'-P_i'v_i)$ 的右减左跳量。即使两侧都把 $P_i(s)$ 归零，导数修正项也未必抵消。

## 3. 弱通量比较与上下夹逼

在 `M7a1D.Transmission` 中，[EllipticSide、Problem、Profile、ComparisonLE](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/TransmissionWeakComparison.lean#L18-L65) 分别指定各侧系数、邻接与正权重、两侧 `SpaceJet2On` 和连续迹、比较不等式。各开侧只需漂移绝对值有有限上界、反应非负及常扩散正，不要求反应有界；`residual` 是算子本身，`Problem.fluxJump` 未减 $J$。

- [comparison](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/TransmissionWeakComparison.lean#L244-L297) 取 `h : ComparisonLE P u v`。两个外端和两开侧算子按 $u\le v$ 方向，`flux` 要求 `P.fluxJump v ≤ P.fluxJump u`。直观检查：若 $u-v$ 在界面取最大值，左导数非负、右导数非正，故 $F(u-v)\le0$；弱不等式可能取等，单靠这一步不能排除最大值。公开证明用指数扰动处理等号。
- [squeeze](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/TransmissionWeakComparison.lean#L299-L306) 取 `ComparisonLE P α u`、`ComparisonLE P u β`，在两个闭区间上逐点给出 $\alpha_i\le u_i\le\beta_i$。这里 $u$ 已给定，定理并不从两个障碍构造解。

[公开中点例](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/examples/DriftTransmission.lean)对应[算例一](../examples/jump.md)。该例和传输文件中的残差恒等式都不推出移动界面的存在唯一性；后者在权重取扩散系数时仅核对符号约定。
