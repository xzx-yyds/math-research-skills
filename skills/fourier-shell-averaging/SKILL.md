---
name: fourier-shell-averaging
description: 对方形二维环面上抛物方程的线性化项作 Fourier 频壳空间平均估计。用格点差排除低频卷积，估算高频尾项和导数损失，区分大谱隙、空壳及非空好壳。不由有限枚举断言存在无穷多个好壳。
---

# Fourier 频壳上的空间平均估计

## 先确定要压小哪一项

在归一化的 $\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$ 上取 $A=-\Delta$，考虑

$$
u_t+\nu A^\beta u+A^\theta F(u)=f,\qquad \nu>0,\quad \beta>0,\quad \theta\ge0.
$$

这里 $A^\beta$ 的微分阶是 $2\beta$。给出线性化点集、状态范数、是否去零模以及所需的小量。以下计算针对 $L^2$ 中的乘法块 $M_a v=a(x)v$。例如光滑反应项的导数给出 $a=g'(u)$。先验证导数公式和系数界，不假设任意非线性都可写成一个乘法块。

固定 $c>h>0$，令 $J=\{k\in\mathbb Z^2:||k|^2-c|\le h\}$，$P$ 为其正交投影。$h$ 是**特征值半宽**，不是半径半宽。保留完整重特征空间。目标量是 $\|P(M_a-\widehat a(0)I)P\|$；非零均值必须另计进线性项。矩阵系数的均值未必是标量。

## 1. 算差集，不凭图形猜间隔

对于壳内输入，输出第 $k\in J$ 项为

$$
\widehat{PM_aPv}(k)=\sum_{\ell\in J}\widehat a(k-\ell)\widehat v(\ell).
$$

给定 $R\ge1$。检查任意不同 $k,\ell\in J$ 是否均有 $|k-\ell|>R$。等价地，对每个 $0<|p|\le R$ 检查 $J\cap(J+p)$ 为空。若仅控制某几个非零 Fourier 系数，按其实际支撑检查。若相交，给出一对格点并核对该系数是否真的非零。几何条件失败不等于算子估计失败。

搜索大壳时，$k=\ell+p$ 要求 $|2\ell\cdot p+|p|^2|\le2h$；先用这条带状条件筛选，再验两端壳条件。若中央无谱，要回到相邻不同谱值核算实际谱隙。空投影的零范数不能充当非空频壳的估计。若要比较耗散跳量和导数损失，可记相邻不同谱值为 $\lambda_-<\lambda_+$。在 $\lambda_\pm\asymp c$ 时，中值定理给出

$$
\frac{\nu(\lambda_+^\beta-\lambda_-^\beta)}{\lambda_+^\theta+\lambda_-^\theta}
\asymp \nu(\lambda_+-\lambda_-)c^{\beta-1-\theta}.
$$

这只是尺度比较，实际所需下界还取决于原问题中的非线性常数。

## 2. 从尾项算到算子范数

若上述间隔通过，去均值后只剩 $|p|>R$。每次 Fourier 平移在全空间保范，前后投影范数至多一，故

$$
\|P(M_a-\widehat a(0)I)P\|\le\sum_{|p|>R}|\widehat a(p)|
\le\Big(\sum_{|p|>R}(1+|p|^2)^{-s}\Big)^{1/2}\|a\|_{H^s}
\le C_s R^{1-s}\|a\|_{H^s},\quad s>1.
$$

末步按 $2^jR<|p|\le2^{j+1}R$ 分组，方框内点数至多 $C(2^jR)^2$，求和比为 $2^{2-2s}<1$。$s=1$ 时这一步不给衰减。若要对一族解一致，必须对全族控制系数范数。

## 3. 把导数和原来的投影放回去

- 对 $A^\theta P$ 乘回 $(c+h)^\theta$。对 $P M_a\partial_j P$，去掉均值项 $\widehat a(0)\partial_jP$ 后乘回 $\sqrt{c+h}$。若用 $\partial_j M_a$ 而非 $M_a\partial_j$，导数在输出侧，不能在原式中交换两者。
- Riesz 变换、Leray 投影等有界 Fourier 乘子保持支撑，可逐项乘其范数。复合乘法中间频率可能离壳再回来，不得擅插 $P$。对时变系数取时间一致上界。
- 例如 $c\to\infty$、$h\le c/2$、$R=c^\sigma$，均匀 $H^s$ 界只给带 $A^\theta$ 的余项 $O(c^{\theta-\sigma(s-1)})$。与目标 $o(c^q)$ 比较时须有严格余量或另证更强尾界。还须分别处理跨壳块、均值和耗散。

交付实际壳、差集证据、系数支撑、尾界、导数因子及未控块。不能据此单独宣布锥条件、惯性流形或临界指数。见[手算与失效例](examples/shell.md)、[格点复算](scripts/check_example.py)。
