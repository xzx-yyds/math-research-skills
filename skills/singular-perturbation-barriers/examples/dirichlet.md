# 三个手算例：分别检验端值、内部残量和跳量

以下均为示例推导，使用[公开比较定理](../references/barriers.md)，不是对这些算例已做形式化验证的声明。全部取 $0<\varepsilon\le1$、区间 $[0,1]$、零 Dirichlet 端值；范数为闭区间最大范数。

## 1. 内部残量为零，误差来自两端

求 $L u=-\varepsilon u''+u=1$ 的解与下列近似的距离。令

$$
h=\sqrt\varepsilon,\quad p=e^{-x/h},\quad q=e^{-(1-x)/h},\quad
\delta=e^{-1/h},\qquad U=1-p-q.
$$

有 $p'=-p/h,\ q'=q/h$，故 $U'=(p-q)/h$，$U''=-(p+q)/\varepsilon$。于是

$$
LU-1=(p+q)+1-p-q-1=0,\qquad U(0)=U(1)=-\delta.
$$

取非对称障碍 $\alpha=U,\ \beta=U+\delta$。两端 $-\delta\le0\le0$，内部 $L\alpha=1\le L\beta=1+\delta$。线性存在唯一性与弱比较给出 $U\le u\le U+\delta$。另取 $0,1$ 作上下解，得 $0\le u\le1$。

**预期结果。** 对每个上述参数，$0\le u-U\le\delta$，且两端达到上界，所以

$$
\|u-U\|_\infty=e^{-1/\sqrt\varepsilon}\le 2\varepsilon
$$

（用 $e^t\ge t^2/2$，$t=1/\sqrt\varepsilon$）。独立代回可得 $u=1-(p+q)/(1+\delta)$。该估计针对 $U$，不是外解 $1$；事实上 $\|u-1\|_\infty=1$。

## 2. 反例：没有反应时，小残量未必给出小误差

令 $L=-\varepsilon\partial_{xx}$，$Lu=\varepsilon$，取 $U=0$。端误差为零，$R=LU-\varepsilon=-\varepsilon$。任意常数 $B$ 都有 $LB=0$，所以 $U+B$ 不能作上解。改用

$$
B(x)=\frac{x(1-x)}2,\qquad B''=-1,\qquad LB=\varepsilon.
$$

**预期结果。** $u=B$ 满足方程和端值，由比较唯一；$\|u-U\|_\infty=1/8$，但 $\|R\|_\infty=\varepsilon\to0$。误差与残量之比是 $1/(8\varepsilon)$。失效的是参数无关的残量换算，不是比较原理。

## 3. 反例：正反应也不能用常数补跳量

在 $\xi=1/2$ 两侧均取 $L=-\varepsilon\partial_{xx}+1$，$Lu=0$；要求 $u$ 连续、$J[u]=u'(\xi+)-u'(\xi-)=-2$。取 $U=0$，开段残量和端误差全为零，但 $J[U]=0$。任意常数平移仍有 $J[U+B]=0$，不满足上障碍要求的 $J[U+B]\le-2$。

取 $d(x)=\min\{x,1-x\}$，$h=\sqrt\varepsilon$。先试 $B=d$：分侧 $LB=d\ge0$，左右斜率为 $1,-1$，故 $J[B]=-2$。下障碍 $0$ 的跳量 $0\ge-2$，比较给出 $0\le u\le d$。若要得到随参数变小的界，试

$$
B_*(x)=h\exp(-|x-\xi|/h).
$$

开段 $B_*''=B_*/\varepsilon$，即 $LB_*=0$；两端 $B_*>0$，界面左右斜率仍是 $1,-1$。故 $0\le u\le B_*$。

**预期结果。** 每个 $\varepsilon$ 下直接代入

$$
u(x)=h\,\frac{\sinh(d(x)/h)}{\cosh(1/(2h))}
$$

可验两端为零、两侧方程成立、左右斜率为 $1,-1$。因 $d$ 在界面最大，$\|u-U\|_\infty=h\tanh(1/(2h))\le h$，并非零。这里的 $\sqrt\varepsilon$ 界来自修正的跳量和尺度，不是单靠内部残量。
