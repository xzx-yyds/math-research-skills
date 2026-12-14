# Dirichlet 热谱：遗漏反馈会改变共振判断

在 $(0,\pi)$ 上用标准正交正弦基，$A=-\partial_{xx}$，$\nu=1,\beta=4$。令有界的有限秩项 $B$ 在前三模上为

$$
B=\begin{pmatrix}0&1&0\\3&0&10\\0&1&0\end{pmatrix},
$$

在其余模上为零。只保留第二模，带外 $d_1=-3,d_3=5,d_j=j^2-4$（$j\ge4$），$\delta=3$ 且 $B_{QQ}=0$。第一模从未来积分，第三模从过去积分。

对时间频率 $\omega$ 记 $z=i\omega$，写 $x=\widehat w_2$，$g_j$ 以下均指右端的 Fourier 系数。解第一、三行并代入第二行：

$$
\widehat w_1=\frac{x+g_1}{z-3},\quad \widehat w_3=\frac{x+g_3}{z+5},\quad
\left(z-\frac3{z-3}-\frac{10}{z+5}\right)x=g_2+\frac{3g_1}{z-3}+\frac{10g_3}{z+5}.
$$

在 $\omega=0$ 处，括号为 $-1$，删除反馈却得到 0。取 $(g_1,g_2,g_3)=(3,2,5)$，右端为 9，故 $(\widehat w_1,x,\widehat w_3)=(2,-9,-4/5)$。核对第二行 $-3\cdot2-10(-4/5)=2$。若只删带外源项，第二模会误算为 $-2$。

这是连续乘子在指定频率处的代数校准，不把常数时间函数当作全轴 $L^2$ 解，也不从一点非零断言整个频轴有正下界。运行 `python3 -B scripts/check_example.py` 以有理数回代并检验两种错误简化。
