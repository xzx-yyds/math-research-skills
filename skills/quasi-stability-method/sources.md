# 来源与范围

## 主来源

Igor Chueshov, Tamara Fastovska, Iryna Ryzhkova.
*Quasi-Stability Method in Study of Asymptotic Behavior of Dynamical Systems*.
Journal of Mathematical Physics, Analysis, Geometry 15(4), 448–501 (2019).
DOI：10.15407/mag15.04.448（由本地论文首页读取，未另做在线题录审计）。

本地原件：
I. Chueshov, T. Fastovska, I. Ryzhkova (2019), *Quasi-Stability Method in Study of Asymptotic Behavior of Dynamical Systems*, Discrete and Continuous Dynamical Systems – Series S (review article, 28 pp.)

SHA256：`0c779da6efe425652d0fc43c2a03fdbf07065a4ac3283e0251bd1b3f425175fa`

54个PDF页；印刷页码=PDF物理页码+447。

## 范围与定位

| 内容 | 印刷页 / PDF页 | 本Skill覆盖 |
|---|---|---|
| DS、吸收性、渐近光滑性 | 449–450 / 2–3 | 基本定义与量词 |
| 替代紧性方法2.1–2.3 | 450–453 / 3–6 | 仅方法导航，不提供完整调用卡 |
| 全局吸引子、梯度等2.4–2.11 | 453–456 / 6–9 | 基础背景；梯度、半连续性及显式维数界不作完整模板 |
| 定义2.12 | 457 / 10 | QS核心 |
| 2.13–2.15 | 458 / 11 | 渐近光滑、存在性与有限维的分开条件 |
| 2.16–2.17 | 459–460 / 12–13 | 指数吸引子与时间Hölder前提 |
| 2.18–2.19 | 460 / 13 | 两半范数结构 |
| 2.20–2.22 | 461 / 14 | 确定泛函导航，不计算阈值 |
| 2.23–2.24 | 462 / 15 | 二阶结构、AQS定义 |
| 2.25–2.27 | 463 / 16 | AQS结论和正则性的附加条件 |
| 2.28 | 464 / 17 | 仅保留入口 |
| §3.1、假设3.1 | 464–465 / 17–18 | 内部阻尼von Karman应用的对象与条件表 |

本次阅读了§2及§3.1的相关正文与原文引用入口，并对PDF物理页10、11、12、15、16、18做了图像核对。§3.2之后的应用章节没有提炼，也不宣称全文审核完毕。

本 Skill 基于公开综述文本层与定向页面公式核对整理而成；所有公式须以原论文为准，本仓库不附带原始 PDF。

## 本次未读取的证明依赖

以下信息来自综述参考文献表，不代表已取得或阅读全文：
- [27] I. Chueshov, *Dynamics of Quasi-Stable Dissipative Systems*, Springer, 2015。
- [39] I. Chueshov and I. Lasiecka, *Long-Time Behavior of Second Order Evolution Equations with Nonlinear Damping*, Mem. Amer. Math. Soc. 195, 2008。
- [41] I. Chueshov and I. Lasiecka, *Von Karman Evolution Equations*, Springer, 2010。

应用中的关键估计与抽象结果的完整证明主要指向这些来源。本Skill不伪造已核实的专著页码，不将综述中的“详见”改写成“本次已证”。

## 转写与术语警告

- nZ、μX的紧性必须给证据；源文紧半范数说明有不完整句子，不应把残句当完整定义。
- 推论2.14称“Assumption 2.13”，相邻实际编号是Proposition 2.13；本Skill已说明引用对象。
- 定义2.16将指数吸引子与inertial manifold并列称呼。本Skill不据此宣称光滑惯性流形存在。
- 假设3.1中是g′、gi′；文本提取容易丢导数撇号，已以PDF p18核对。
- X̃/H̃的波浪号及范数拓扑不能省略。
- 本次未审核所有来源定理证明，也未核对全部应用细节或进行Lean验证。

## 发布边界

本 Skill 为独立整理的方法分析笔记，不附带任何受版权保护的原 PDF；MIT 许可证仅适用于本笔记与结构，不授予源论文或专著的再分发许可。
