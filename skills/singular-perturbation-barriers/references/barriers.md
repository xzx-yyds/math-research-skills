# 公开定理与障碍的具体选法

以下链接固定到 `singular-perturbation-framework` 的同一提交。定理名指公开声明；为便于手算，部分正则性条件采用更强的充分条件。标为“推算”的公式用于选择障碍，不额外声称有同名形式化定理。

## 有序上下解：存在而非任意解的估计

- [DriftDirichlet.lean：elliptic_1d_drift_semilinear_exists](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L52-L68) 处理闭区间光滑障碍。
- [DriftCornerDirichlet.lean：elliptic_1d_drift_single_corner_barrier_exists](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftCornerDirichlet.lean#L95-L222) 给出带漂移的单折点情形及变换。[SingleCornerJet](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/CoupledRoots/ScalarCornerDirichlet.lean#L16-L45) 中分点记录的是真实单侧导数；光滑障碍可任选内点作为分点。

以 $\mathcal N[u]=-\nu u''-a u'+F(x,u)$ 为准，$\nu>0$ 为常数，$a\in C^1([l,r])$。在原变量先核实上下解，再令

$$
q=\frac{a}{2\nu},\quad W(x)=\exp\!\left(\int_l^x q(y)\,dy\right),\quad z=Wu,
\qquad V=\nu(q^2+q')=\frac{a^2}{4\nu}+\frac{a'}{2}.
$$

因为 $W'=qW,\ W''=(q^2+q')W$，有

$$
-\nu z''+G(x,z)=W\mathcal N[u],\qquad
G(x,z)=V(x)z+W(x)F(x,z/W(x)).
$$

$W>0$ 保持序与残量符号，端值变为 $Wg$。对连续的障碍 $w$，以右减左记跳量，有 $[(Ww)']=W[w']$，故下障碍向上折、上障碍向下折，允许斜率相等。当两侧分别光滑到分点时，这也符合 $-\nu w''$ 的点质量系数 $-\nu[w']$。**推算**：若 $U$ 连续且只有一个折点 $\xi$，试 $B=D-k|x-\xi|$，取 $2k\ge|[U']|$ 及 $D\ge k\max\{\xi-l,r-\xi\}$，则 $B\ge0$ 且 $[U'-B']\ge0\ge[U'+B']$；端值和开段残量仍须验算。

原带上的上斜率为 $K$ 时，变换带 $[W\alpha,W\beta]$ 上 $G$ 的上斜率不超过 $V(x)+K$。取 $c=\max\{1,\sup_I V+K\}$，于是 $cz-G(x,z)$ 非减，迭代时把 $-\nu z''+cz$ 放在左边。原变量无漂移时就是 $cs-F(x,s)$，不是 $F(x,s)-cs$。

**反例（推算）。** 在 $[0,1]$ 取零端值、$a=0$、$F(x,s)=-\nu\pi^2s$。上斜率可取 $K=0$，$0$ 与 $\sin(\pi x)$ 为有序上下解，但 $u=A\sin(\pi x)$ 对任意实数 $A$ 都满足方程。带内解不唯一，且 $A=2$ 的解不在带内。

**限制。** 若 $a$ 在界面跳跃或通量权重不相等，上述简单跳量恒等式不能照搬到加权通量。即使 $W$ 连续，额外项仍可能为 $(\kappa_R W'_+-\kappa_L W'_-)w(\xi)$。变换后若只用全局范数，正反变换可带来 $\max_I W/\min_I W$；例如 $a\equiv1$ 时该比为 $e^{(r-l)/(2\nu)}$。若已有 $W(U-B)\le z\le W(U+B)$，逐点除以 $W$ 即可，不必损失此因子。$c$ 或 $K$ 依赖参数不妨碍逐参数存在，但需核对它们是否进入最终误差常数。

## 线性比较：区分两种指数函数

记 $L=-\nu\partial_{xx}-a\partial_x+b$，$Lu=f$，$b\ge0$。[弱比较](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L251-L258) 要求比较双方均为闭区间 $C^2$ 函数，漂移连续、两端有序及内部算子有序；[线性存在唯一性](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/DriftDirichlet.lean#L318-L368) 还要求 $a\in C^1(I)$ 和 $b,f$ 连续。

**逐参数构造。** 取 $A\ge\sup_I|a|$，$\gamma=A/\nu+1$，$E=e^{\gamma(r-l)}-e^{\gamma(x-l)}\ge0$。直接计算

$$
LE=\gamma(\nu\gamma+a)e^{\gamma(x-l)}+bE\ge\nu\gamma.
$$

于是 $\pm(\max_{\partial I}|g|+\|f\|_\infty E/(\nu\gamma))$ 可作上下解。这个构造保证每个给定 $\nu$ 有解；唯一性来自比较。即使 $A=0$，分母也只剩 $\nu$；固定 $A>0$ 时指数又会增长。不能由此宣称小参数一致有界。

**吸收局部残量（推算）。** 令 $\nu=\varepsilon$，$d_L=x-l,\ d_R=r-x$，$P_i=e^{-\mu d_i/\varepsilon}$，$\mu>0$。按[左右层残量恒等式](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/BoundaryLayerTools.lean#L162-L180)，

$$
LP_L=\left(\frac{\mu(a-\mu)}{\varepsilon}+b\right)P_L,\qquad
LP_R=\left(\frac{\mu(-a-\mu)}{\varepsilon}+b\right)P_R.
$$

若 $a\ge a_0>\mu>0$，$|LU-f|\le H P_L+D\varepsilon$，端差不超过 $M\varepsilon$，其中 $H,D,M\ge0$，可用

$$
B=\varepsilon\left(M+\frac{D}{a_0}(r-x)+\frac{H}{\mu(a_0-\mu)}P_L\right).
$$

仿射项给出至少 $D\varepsilon$，指数项给出至少 $HP_L$，故弱比较给出 $\|u-U\|_\infty\le\varepsilon(M+D(r-l)/a_0+H/[\mu(a_0-\mu)])$。需要固定区间和与 $\varepsilon$ 无关的这些常数。若 $a\le-a_0$，对应右层残量要换成 $P_R$，仿射项改用 $x-l$。这说明即使 $b=0$，也可能用漂移控制误差。

## 固定界面：另查通量

[TransmissionWeakComparison.lean 的 ComparisonLE](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/TransmissionWeakComparison.lean#L18-L65) 和 [squeeze](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/TransmissionWeakComparison.lean#L299-L306) 用两相邻区间、各侧扩散系数为正的常数、有界漂移、非负反应、正通量权重和连续拼接。比较 $w\le v$ 时要求外端和两侧算子同序，但**右通量减左通量**满足 $J[w]\ge J[v]$。权重不必等于体内扩散系数。

[已有两区内层一致误差定理](https://github.com/xzx-yyds/singular-perturbation-framework/blob/b79da95923dfb6b421d608b4cbe2fda63ef417d5/SingularPerturbation/Framework/OneDim/BoundaryLayerTools.lean#L407-L425) 对两侧同为 $\varepsilon$ 的扩散、固定正权重和固定跳量、分侧均为 $C^1$ 的漂移系数、反应系数和源项（反应系数非负），要求左漂移 $a_L\le-\alpha_L<0$、右漂移 $a_R\ge\alpha_R>0$。它针对指定的两侧复合近似给出闭区间 $C\varepsilon$ 界，不是任意残量到解误差的换算公式。
