# 公开依据及使用限制

以下列出可直接定位的网页和所用内容。写作建议不是期刊统一规定；稿件的数学结论仍须由对应证明或数据支持。

- **Steven L. Kleiman（Glenn P. Tesler 协作），[Writing a Math Phase Two Paper](https://web.mit.edu/mathp2/www/piil.html)**，1999。见 [title](https://web.mit.edu/mathp2/www/piil.html#title)、[abstract](https://web.mit.edu/mathp2/www/piil.html#abstract)、[citation](https://web.mit.edu/mathp2/www/piil.html#citation)、[Keep the notation simple](https://web.mit.edu/mathp2/www/piil.html#simplenotation)。用于核对题名和摘要的信息分工、引用定位及记号简化。原文面向特定课程，不照搬其格式要求。
- **Terence Tao，[Use the introduction to “sell” the key points of your paper](https://terrytao.wordpress.com/advice-on-writing-papers/use-the-introduction-to-%E2%80%9Csell%E2%80%9D-the-key-points-of-your-paper/)**。见讨论与前人工作比较、主结果和非正式表述的段落。用于安排引言；说明工作意义不等于获得优先权证明。
- **Dimitri P. Bertsekas，[Ten Simple Rules for Mathematical Writing](https://www.mit.edu/~dimitrib/Ten_Rules.html)**。看网页上部列出的讲座提纲，尤其是记号与结果表述的一致性、说明的详略、例与反例。这里只据该提纲，不以网页附带的生成式文章为依据。
- **Tobin A. Driscoll、Richard J. Braun，[Fundamentals of Numerical Computation](https://fncbook.com/)，[Conditioning of linear systems](https://fncbook.com/condition-number/)**。在线版式 (2.8.3) 给出右端扰动的绝对界；Definition 2.8.2、式 (2.8.9) 定义线性方程组的残量（residual）为 $b-A\tilde x$；式 (2.8.11) 是相对误差与相对残量的关系。后者需要分母非零，不能直接当作绝对误差界。若在线编号变化，可按小节 “Residual and backward error” 查找。

[写作示例](../examples/residual.md)采用上述残量符号约定，矩阵、近似向量、参数取值和推导均在例内给出。它不依赖文献中的数值实验，也不把二维线性算例外推到一般非线性方程。
