# 已知回归：非零通量跳跃

本例源于[公开同题算例](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/examples/DriftTransmission.lean)。**不是新盲题，不能用来证明未知题的成功率。** 下游不导入原算例。以下明确拆开库定理的验收与符号的独立验算；不是一次已经完成的 Lean 运行记录。

## 原始数据与验收目标

在左闭区间 $L=[0,1/2]$、右闭区间 $R=[1/2,1]$ 上分别求具有连续二阶导数的实函数 $u,v$，端点导数取各自区间内的导数。两侧扩散与通量权重均为 1，漂移、反应系数、源项和外端值均为 0。要求

$$
-u''=0\quad(0<x<1/2),\qquad -v''=0\quad(1/2<x<1),
$$
$$
u(0)=v(1)=0,\qquad u(1/2)=v(1/2),\qquad v'(1/2)-u'(1/2)=1.
$$

1. **库消费目标**：存在一对 $u,v:\mathbb R\to\mathbb R$ 满足上述条件，且对任意满足同一组条件的 $p,q$，有 $u|_L=p|_L$、$v|_R=q|_R$。只要求两闭侧分别相等，不要求延拓到全实轴后相等，也不要求导数跨界面连续。必须调用公开存在唯一性定理并保留其存在与唯一性两部分。
2. **符号目标**：独立验算给定仿射见证及其反号负例。Lean 探针只另证两组斜率的残差值，**不**把界面值写成已由下游 Lean 证明的结论。若验收要求在 Lean 内得到界面值，还须构造两侧导数数据、证明仿射对满足解结构，再用同一对解的 `EqOn` 在界面取值；本探针对此要求不够。

## 无需 Lean 的精确核对

取 $u(x)=-x/2$、$v(x)=(x-1)/2$。仿射函数二阶导数恒零；外端值为零，公共迹为 $-1/4$。按右减左，残差为 $1/2-(-1/2)-1=0$。把两个函数同时取负，方程、外端值与迹相等仍成立，但公共迹变成 $1/4$，残差变成 $-2$，故不满足原题。不能把规定跳跃改为 $-1$ 来接受该负例。

在 `examples/` 下运行 [Python 标准库检查](check_witness.py)：

```sh
python3 -B check_witness.py
```

预期输出：

```text
positive: trace=-1/4, jump residual=0
negative: trace=1/4, jump residual=-2
```

检查使用有理数精确计算两端值、迹差、公共迹及跳跃残差，不从有限采样推断微分方程或唯一性。

## 固定公开依据及 Lean 复跑

- [区间定义](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/Core.lean#L18-L29)与[闭侧导数数据](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/Core.lean#L232-L237)。[残差和解结构](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftTransmission.lean#L19-L42)按 `κR*dR - κL*dL - J` 取向；`Nonempty` 表示存在该结构的见证。
- [公开定理](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftTransmission.lean#L79-L90)：两区间相邻；四个正参数均为 1；零漂移在闭侧为 $C^1$，零反应系数连续且非负，零源项连续。由这些数据直接应用，无须假设已知解。`κL = 0` 会违反严格正性；这是入口前提不满足，与符号负例不同。
- [集成说明](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/README.md#lake)、[工具链](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/lean-toolchain)、[包名和直接依赖](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/lakefile.toml)、[传递锁](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/lake-manifest.json)：Lean 4.35.0；Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`。核对下游锁中的框架本身和上游锁中全部九个 Git 包，不能只核对 Mathlib。

从 `examples/` 开始，先将 `DEST` 设为获准的仓外空目录，复制这三份输入：[工具链](consumer/lean-toolchain)、[配置](consumer/lakefile.toml)、[探针](consumer/Probe.lean)。

```sh
cp consumer/lean-toolchain consumer/lakefile.toml consumer/Probe.lean "${DEST:?}"
cd "$DEST"
MODULE=SingularPerturbation.Framework.OneDim.DriftTransmission
```

依次执行[消费者复跑步骤](../references/consumer.md)。未附首次生成的下游锁或缓存；首次解析需另获授权，缺依赖时不应直接声称可离线运行。预期 `ExternalFlux.solve` 的类型保留 `∃ u v`、`Nonempty`、`∀ p q` 和两侧 `EqOn`；`correct_slopes`、`reversed_slopes` 分别给出 0 与 −2。负例是证明错误斜率的残差确实为 −2，不是让整个文件编译失败。三项的编译、警告和公理输出均须实跑后记录。
