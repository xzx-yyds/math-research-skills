# 四种证明写法与版式参照

只取能解释眼前选择的几行。以下假设各自独立，记号、估计、极限方法和章节数都不照搬。长证明也按实际依赖分段，已有引理只引所需的式子。

## 一、由误差反推两个参数

设 $0<\varepsilon<1$，$a\in\mathbb R$，$b>0$。若截断误差、替换误差和余项分别给出下式三项，$C>0$ 与 $\varepsilon$ 无关，怎样选固定的 $\theta,\eta>0$ 才能让这个上界趋零？

$$
0\le E_\varepsilon\le C(\varepsilon^{\theta-a}
 +\varepsilon^{\eta-\theta}+\varepsilon^{b-\eta}).
$$

第一项要求 $\theta>a$，末项要求 $\eta<b$，中间项还把两者连起来。令 $m=\max\{0,a\}$，则须有 $m<\theta<\eta<b$。这样的参数存在当且仅当 $b>m$。

取 $d=(b-m)/3$，依次令 $\theta=m+d,\ \eta=m+2d$，三个指数为 $m-a+d,d,d$，故 $E_\varepsilon\le3C\varepsilon^d$。

在 $b=a>0$ 时三指数之和为零，至少一项不衰减。失去的是这个上界的衰减保证，并未证明误差不收敛；等分余量也不自动给出最优阶。

## 二、为什么要留一部分耗散？为什么另加能量？

要让 $E(0)\le R^2$ 推出 $E(t)\le R^2$，只需保住 $E'+aE\le aR^2$。设 $E$ 非负、绝对连续，$a>0,b\ge0$ 为常数，几乎处处有 $E'+2aE\le2b\sqrt E$。用 $2b\sqrt E\le aE+b^2/a$ 只吸收一半耗散，余下的正好可取 $R=b/a$。若 $E(0)\le R^2$，乘 $e^{at}$ 积分得

$$
E(t)\le e^{-at}E(0)+(1-e^{-at})R^2\le R^2.
$$

若因正则性不足而改用投影近似，先指出直接测试时哪次配对无意义，再给与截断无关的界及去截断依据。

再看终端条件。设 $a>0$，$P,Q$ 是 Hilbert 空间上的互补正交投影，$w(t)$ 为该空间中的曲线。记 $N=\|w\|^2$，$V=\|Qw\|^2-\|Pw\|^2$。在 $[0,T]$ 上若 $e^{2at}V$ 不增，则 $Pw(T)=0$ 足以保证

$$
e^{2at}V(t)\ge e^{2aT}V(T)=e^{2aT}N(T)\ge0.
$$

初端非负不能替代终端非负。两项几乎抵消时，$V$ 又控制不了 $N$。为此要从原估计找余量：例如若 $V,N$ 绝对连续，且几乎处处有

$$
V'+2aV\le-\gamma N,\qquad N'+2aN\le K N,\qquad \gamma,K>0,
$$

取 $0<\delta\le\gamma/K$，令 $W=V+\delta N$，则 $W'+2aW\le(-\gamma+\delta K)N\le0$。因此 $\delta\|w(t)\|^2\le W(t)\le e^{-2at}W(0)$。这两条附加估计不能从单调性臆推。

## 三、先造极限，再拆变动输入的误差

设 $X,Y$ 为赋范空间，$Y$ 完备。设 $F_t:X\to Y$ 满足对所有 $t,h\ge0$，

$$
\sup_{x\in X}\|F_{t+h}(x)-F_t(x)\|\le A e^{-\lambda t},\qquad A,\lambda>0.
$$

先比较两个近似。对整数 $m\ge n\ge0$ 取 $t=n,h=m-n$，界与 $m$ 无关，故每个 $x$ 的像列是 Cauchy 列。由完备性可定义 $F(x)=\lim_n F_n(x)$。

再比较近似与极限。固定实数 $t\ge0$，取整数 $n\ge t,h=n-t$。先逐点令 $n\to\infty$，再取上确界，得到

$$
\sup_{x\in X}\|F_t(x)-F(x)\|\le A e^{-\lambda t}.
$$

前一界构造 $F$，后一界给全时间误差，两者不能合删。若另有 $\operatorname{Lip}(F_n)\le L$，只需固定 $x,y$ 逐点过极限，即有 $\|F(x)-F(y)\|=\lim_n\|F_n(x)-F_n(y)\|\le L\|x-y\|$；这一步不需要一致收敛。

只有输入也变时才补下一步。以 $x_n\to x$、$y_n\to y$ 为例，选用满足精确关系 $y_n=F_n(x_n)$ 的近似点来证 $y=F(x)$。插入 $F(x_n)$，先固定输入换映射，再固定映射换输入：

$$
\begin{aligned}
\|y-F(x)\|&\le\|y-y_n\|+\|F_n(x_n)-F(x_n)\|+\|F(x_n)-F(x)\|\\
&\le\|y-y_n\|+A e^{-\lambda n}+L\|x_n-x\|\longrightarrow0.
\end{aligned}
$$

左端与 $n$ 无关，故为零。单看变动输入，$\|F_n(x_n)-F(x)\|\le A e^{-\lambda n}+L\|x_n-x\|$。若只求趋零，用 $F_n$ 在这些输入上一致收敛到 $F$，再用 $F$ 在 $x$ 连续就够。

## 四、匹配原像与短时压缩是两个问题

设 $H$ 为 Hilbert 空间，$P,Q$ 为互补正交投影，$G:PH\to QH$，$M=\{r+G(r):r\in PH\}$。设 $S(t)$ 是 $H$ 上的半群，已证 $S(t)M\subseteq M$。要证反向包含，给定 $p+G(p)\in M$，只需匹配 $P$ 分量，因为终点在图上，$Q$ 分量已由它确定。所求方程是

$$
D_t(r):=PS(t)(r+G(r))=p,\qquad D_t:PH\to PH.
$$

满射就能取一个 $r$，代回得 $S(t)(r+G(r))=p+G(p)$。若还单射，才写 $r=D_t^{-1}(p)$。这里没有对整个半群求逆。

若要为一般初始图证明 $D_h$ 双射，不能先用图不变或预设逆式。令 $R_h=D_h-I$，则

$$
D_h(r)=p\quad\Longleftrightarrow\quad r=p-R_h(r).
$$

若 $\operatorname{Lip}(R_h)\le q<1$，右端定义了完备空间 $PH$ 到自身的压缩映射，故每个 $p$ 恰有一个原像。存在性给出满射，唯一性给出单射。

推广到有限时间 $t>0$，须有适用于各步的统一短时范围 $0<h\le h_0$，且每次所得图仍满足假设。此时选正整数 $k$ 使 $h=t/k\le h_0$，由半群性依次复合各步在相应图上的坐标双射即可。

---

**版式参照（不作证明依据）**

Elgindi 与 Widmayer，arXiv:1410.1415v2：§1.3 看路线和记号，命题 2.1 看分段，定理 3.2 看估计链，定理 4.2 看如何只展开与前证不同的两步。不用这些版式为其他方程作证。
