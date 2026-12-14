---
name: parabolic-schur-reduction
description: 对线性抛物演化方程在全时间轴上作共振带 Schur 补消元。按谱符号构造双向 Green 算子，估计带外反馈、重建原解并检查残差。区分全轴 L² 问题、初值问题和逐时矩阵消元。
---

# 全轴抛物方程的共振带消元

## 1. 固定函数空间与符号

设 $A$ 为非负自伴算子，具有离散谱和完备正交特征基，$\nu>0$。考虑

$$
(\partial_t+D)w=B(t)w+g,\qquad D=\nu A-\beta I,\qquad X=L^2(\mathbb R;H).
$$

例如对 $u_t+\nu Au=Bu+f$ 取 $w=e^{\beta t}u$，则 $g=e^{\beta t}f$。必须验证加权后的数据和待求解所属空间。以下取强解域 $H^1(\mathbb R;H)\cap L^2(\mathbb R;D(A))$，$g\in X$，$B(t)$ 强可测且一致有界。全轴有界解、周期解与全轴平方可积解不是同一问题。

令 $P$ 为固定有限秩谱投影，保留靠近 $\beta$ 的模态；$Q=I-P$，要求带外 $d_j=\nu\lambda_j-\beta$ 满足 $|d_j|\ge\delta>0$。写 $x=Pw,y=Qw$，记 $B_{PQ}=PBQ$ 等。时变投影需额外处理 $P'w$，此处不适用。

## 2. 构造带外逆，而不是删除带外项

令 $G=(\partial_t+D_Q)^{-1}$ 作用于 $QX$。对 $h\in QX$，逐模态取

$$
(Gh)_j(t)=\begin{cases}
\int_{-\infty}^t e^{-d_j(t-s)}h_j(s)\,ds,&d_j>0,\\
-\int_t^\infty e^{-d_j(t-s)}h_j(s)\,ds,&d_j<0.
\end{cases}
$$

直接求导检查负号。时间 Fourier 乘子为 $(i\omega+d_j)^{-1}$，故 $\|G\|\le1/\delta$，$\|\partial_t Gh\|_X,\|D_QGh\|_X\le\|h\|_X$。这里用到自伴谱分解；非正规算子只知道谱到虚轴的距离不够。未来积分也说明这不是带初值的因果求解法。

## 3. 求 Schur 补并重建

先证明 $I-GB_{QQ}$ 在 $QX$ 可逆。一种充分检验为 $r=\|GB_{QQ}\|<1$，此时 Neumann 级数给出

$$
T=(I-GB_{QQ})^{-1}G,\qquad \|T\|\le[\delta(1-r)]^{-1}.
$$

由 $y=G(B_{QQ}y+B_{QP}x+Qg)$ 可知重建的 $y$ 仍在强解域。消去 $y$ 得

$$
(\partial_t+D_P-B_{PP}-B_{PQ}TB_{QP})x=Pg+B_{PQ}TQg,
\qquad y=T(B_{QP}x+Qg).
$$

反馈范数至多 $\|B_{PQ}\|\|T\|\|B_{QP}\|$。投影原解得到约化解；反向代回两行得到原解。齐次时 $x=0$ 强制 $y=0$。非齐次时即使 $x=0$ 也须保留 $TQg$。约化后空间维数有限，但 $T$ 一般跨时间作用，不能把它换成逐时矩阵逆。

## 4. 回代检验

对试探解记 $R=(\partial_t+D-B)(x+y)-g$，$y_*=T(B_{QP}x+Qg)$。则

$$
y-y_*=TQR,\qquad R_{\rm red}=PR+B_{PQ}TQR,
$$

其中 $R_{\rm red}$ 是约化式左减右。报告两块残差、反馈和重建误差；要从残差控制 $x$ 还需约化算子的下界。$r\ge1$ 只说明此充分检验没有给出逆。

若 $B$ 含未控制的一阶导数，先选择能使各复合算子有界的空间并重做域与范数估计，不沿用本页有界扰动常数。对半轴或有限窗重新加入边界项。见[热模态正反例](examples/feedback.md)、[精确回代](scripts/check_example.py)。
