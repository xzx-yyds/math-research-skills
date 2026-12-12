# 修改示例：二阶残量能否保证二阶误差？

## 输入与任务

把下列说法改成标题、摘要、引言和一个带证明的命题。已知 $0<\varepsilon\le1$，$A_\varepsilon=\operatorname{diag}(1,\varepsilon)$，$b_\varepsilon=(1,\varepsilon)^T$。近似解只满足残量的无穷范数不超过 $M\varepsilon^2$，其中 $M>0$ 与参数无关。要求判断能否对所有这样的近似解给出二阶绝对误差界。

**修改前（待纠正）**：“本文首次证明了二阶精度。为避免任何疑问，我们强调矩阵总是可逆，所以残量为二阶时，误差显然也是二阶。”

## 修改后：正文

### 一族对角线性方程组的残量与绝对误差

**摘要。** 对角元分别为 $1$ 和 $\varepsilon$ 的线性方程组中，二阶残量一般只能保证一阶绝对误差。逐分量求解误差方程可知，这一估计在无穷范数下可取等号。若第二个残量分量另有三阶上界，则误差有二阶上界。

**引言。** Driscoll 与 Braun 在《Fundamentals of Numerical Computation》[式 (2.8.3)](https://fncbook.com/condition-number/) 中用逆矩阵的范数控制右端扰动引起的解的变化。这里考察一个具体问题：矩阵对每个正参数都可逆时，残量的阶能否保留到误差中？以下对角矩阵使两个分量受到的放大倍数可以直接比较。

**问题与记号。** 设 $0<\varepsilon\le1$，令

$$
A_\varepsilon=\operatorname{diag}(1,\varepsilon),\qquad
b_\varepsilon=(1,\varepsilon)^T,\qquad
A_\varepsilon x_\varepsilon=b_\varepsilon.
$$

对 $v\in\mathbb R^2$ 定义残量 $r=b_\varepsilon-A_\varepsilon v$，记 $\|r\|_\infty=\max(|r_1|,|r_2|)$。

**命题。** 任给 $M>0$，对所有 $0<\varepsilon\le1$ 和所有满足 $\|r\|_\infty\le M\varepsilon^2$ 的 $v\in\mathbb R^2$，均有

$$
\|x_\varepsilon-v\|_\infty\le M\varepsilon.
$$

此界可取等号。若另有 $|r_2|\le K\varepsilon^3$，其中 $K>0$ 与 $\varepsilon,v$ 无关，则 $\|x_\varepsilon-v\|_\infty\le\max(M,K)\varepsilon^2$。

**证明。** 因 $\varepsilon>0$，方程的唯一解是 $x_\varepsilon=(1,1)^T$。由 $A_\varepsilon(x_\varepsilon-v)=r$ 得

$$
\|x_\varepsilon-v\|_\infty
=\max\{|r_1|,|r_2|/\varepsilon\}
\le\max\{M\varepsilon^2,M\varepsilon\}=M\varepsilon.
$$

取 $v=(1,1-M\varepsilon)^T$，则 $r=(0,M\varepsilon^2)^T$，上式取等号。此时误差除以 $\varepsilon^2$ 为 $M/\varepsilon$，随 $\varepsilon\downarrow0$ 无界。若 $|r_2|\le K\varepsilon^3$，则第二项 $|r_2|/\varepsilon\le K\varepsilon^2$，代回等式即得末项结论。证毕。

## 写作说明（不并入正文）

- **删除与保留。** 无依据的“首次”和“为避免任何疑问”删去。保留 $\varepsilon>0$ 以说明可以相除，保留 $\varepsilon\le1$ 以比较两项；逐个可逆不等于逆矩阵范数一致有界。引言引用的是一般扰动关系，等号例直接计算，不声称改进教材结果。
- **被否定与未闭合。** “对所有合格近似解均为二阶”已被等号例否定。若另有一种特定算法，只给出第二分量中二次项形式抵消的推导，不能据此断定该算法失败，也不能套用命题后半段。可写：“形式配平中，第二分量的二次项抵消。尚缺余项估计 $|r_2|\le K\varepsilon^3$（$K$ 与参数无关），故目前对该算法只得到上述一阶上界。”这里仍以输入中的总残量界成立为前提。不能把新增条件偷偷写成原算法的已知性质。
- **有限观察。** 对另一组明确给出的近似 $v=(1,1-\varepsilon^2)^T$，取 $\varepsilon=1/2,1/4,1/8$，手算绝对误差依次为 $1/4,1/16,1/64$。只读这三个数可写“在这三点上，参数每减半，误差变为原来的四分之一”。要写“对所有参数成立”，依据应是代入得 $r=(0,\varepsilon^3)^T$ 和上面的误差恒等式，而非这三个数。这不是该未指明算法的实验数据。

**手工复核。** 遮住修改稿，从 $x_\varepsilon-v$ 的两个分量重新推算；再令 $M=1$、$\varepsilon=1/4$。等号例的残量范数应为 $1/16$、误差为 $1/4$；后一组的残量范数为 $1/64$、误差为 $1/16$。最后检查摘要中二阶误差前的“若”是否保留。删掉它，等号例就会与摘要冲突。

[来源与适用范围](../references/sources.md) · [返回写作步骤](../SKILL.md)
