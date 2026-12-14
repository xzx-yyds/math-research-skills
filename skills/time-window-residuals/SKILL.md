---
name: time-window-residuals
description: 将全轴一阶抛物演化算子的 L² 残差下界与滑动有限时间窗联系起来，计算截断导数代价、共振热模态和伴随检验。用于辨别有限窗正下界能否给出全轴一致估计。
---

# 全轴抛物估计的滑动时间截断

## 1. 先写清最小模

设 $X=L^2(\mathbb R;H)$，$H$ 为可分 Hilbert 空间。考虑局部时间算子

$$
L=\partial_t+\nu A+B(t)-\beta I,\qquad \nu>0,\quad \beta\in\mathbb R,
$$

其中 $A$ 非负自伴，$B(t)$ 为强可测且一致有界的算子族，域为 $\mathcal D=H^1(\mathbb R;H)\cap L^2(\mathbb R;D(A))$。定义

$$
\mu=\inf_{0\ne u\in\mathcal D}\frac{\|Lu\|_X}{\|u\|_X},\qquad
\rho(T)=\inf_{a\in\mathbb R}\inf_{\substack{0\ne v\in\mathcal D\\\operatorname{supp}v\subset[a,a+T]}}\frac{\|Lv\|_X}{\|v\|_X}.
$$

$T>0$。支撑限制意味着两个端点零迹，不是自由端点、周期条件或只给初值。要有**所有起点**的下界。试一个函数所得比值是上界；只测几个窗口也不能提供全局下界。

## 2. 把时间截断的损失精确算出

取 $\chi(s)=\sqrt{2/T}\sin(\pi s/T)$ 于 $[0,T]$，其余为零。它属于 $H^1$ 且 Lipschitz；零迹使弱一阶导数没有端点原子。记 $\chi_a(t)=\chi(t-a)$。则 $\chi_a u\in\mathcal D$，且

$$
L(\chi_a u)=\chi_a Lu+\chi'_a u.
$$

对固定 $t$ 积遍 $a$，三项分别用 $\int\chi^2=1$、$\int(\chi')^2=\pi^2/T^2$、$\int\chi\chi'=0$。最后一项消去平方展开中的实部交叉项，**不是在每个窗内分别为零**。由 Fubini 和 Cauchy–Schwarz，

$$
\rho(T)^2\|u\|_X^2\le\int_{\mathbb R}\|L(\chi_a u)\|_X^2\,da
=\|Lu\|_X^2+\frac{\pi^2}{T^2}\|u\|_X^2.
$$

除以 $\|u\|_X^2$ 并取下确界；反向只需比较试函数类：

$$
\max\{0,\rho(T)^2-\pi^2/T^2\}\le\mu^2\le\rho(T)^2.
$$

## 3. 使用与停点

- 若已严格证明 $\rho(T)\ge b>\pi/T$，则 $\mu\ge\sqrt{b^2-\pi^2/T^2}$。等号不给正下界。若只知道 $b\le\pi/T$，该信息不能裁决 $\mu$。跨参数一致性要检查扣除后下界的下确界。
- 若目标是全轴双射，要另查伴随。对上述域，时间 Fourier 变换和 $A$ 的谱表示给出未扰动闭算子及其伴随（乘子 $\pm i\omega+\nu\lambda-\beta$），有界扰动取伴随后域不变。对 $L^*=-\partial_t+\nu A+B(t)^*-\beta I$ 重做截断，导数项反号，平方代价相同。$L$ 下界为正给单射和闭值域，$\ker L^*=0$ 给稠密值域，两者合用才得满射。
- 若已消元而出现时间积分算子 $K$，还要估计 $K(\chi_a u)-\chi_a Ku$；若有二阶时间导数，乘积法则和端点正则性都要重做。不可直接套此常数。

报告时间窗、端点条件、起点覆盖、残差上下界方向、扣除后的余量和是否核过伴随。见[热方程校准](examples/heat.md)及[区间判别脚本](scripts/check_example.py)。
