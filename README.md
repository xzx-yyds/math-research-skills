# math-research-skills

面向数学与偏微分方程（PDE / 奇异摄动 / 动力系统）研究、论文写作、独立审查、教案编写与 Lean 4 形式化证明的可复用 Agent Skills 套件。

所有工作流类 Skill 均遵循**提问式模型选择（Question-Driven Model Selection）**：**不预设固定模型、推理档位或审查轮数**，每次启动前均先向用户提问确认本次使用的模型、推理强度与轮次上限。

---

## 核心原则

1. **提问式模型选取与角色解耦**：所有多角色/独立审核类 Skill（写作双环、论文复核、Lean 独立审核）均只定义角色槽位，不硬编码具体厂商或模型名，每次开工前由用户临时指定。
2. **术语规范与反防质疑废话**：优先使用本领域通行标准术语（保留术语须有可核查前人文献出处）；无必要固定名称时直接说明数学对象、条件或操作，不自造词、不以生造词替换原词；删除仅用于防质疑而不推进论证的套话，保留实质数学边界。
3. **公正客观、零伪造、防假独立**：不讨好用户、严禁伪造或篡改推导/引用/数据；前期参与方案与写作的会话不得冒充后置零剧透独立盲审人；原稿冻结并逐字节 SHA-256 核验。
4. **全面脱敏与零本机绑定**：无硬编码本机路径、账号或私有服务，支持直接装入 Antigravity、Codex、Claude Code、OpenCode、Cursor 等兼容标准 `SKILL.md` 的 Agent 环境。

---

## 包含的 24 个独立可复用 Skill

Skill 不授予工具、文件或派发权限。承重定理的外部证明工具在通用流程中可选；适用的本地规则若要求指定工具或更严格的隔离、次数限制，须遵守，不可用时停报受影响项。

领域方法是参考，不是必经步骤。只在指定方法或需要具体公式、适用条件或算例时选读，不因出现小参数、界面或吸引子就预选路线。

小参数问题可在冻结定理契约时直接选用下列空白清单，无须启动双环。Spec、论文复核与 Lean 方向审核共用同一份问题；盲窗不得接收作者填写版、风险提示或交接记录。新窗或空目录本身不能证明隔离。

| Skill 目录 | 类型 | 核心用途 | 开工前必问确认项 |
|---|---|---|---|
| [`skills/explore-hard-problems`](./skills/explore-hard-problems/SKILL.md) | 难题探索复盘 | 对照一般原题评估已有尝试、分析失败或决定是否换路；也可按明确要求提供提问卡。开始自由探索时不自动加载 | 复盘时确认原题与不可改条件、复盘范围、模型与推理档位、轮次上限与停止条件；只取提问卡时免问 |
| [`skills/research-spec-receipt-loop`](./skills/research-spec-receipt-loop/SKILL.md) | 科研规划与执行 | **方案工程书（Spec）↔ 事前风险拆解与执行回执（Receipt）双环**：自由探索默认不启动。目标冻结后、完整初稿及证据冻结前，只有高代价决定可检验、满足三项条件且获当次授权时，才启动两闸预审与单写手交接（纯理论 / 混合计算） | 角色 A / B 的模型与档位、往返上限 `L`、写权与停止条件 |
| [`skills/math-paper-writing`](./skills/math-paper-writing/SKILL.md) | 数学论文正文写作 | 从已有证据起草或改写中文标题、摘要、引言与定理证明，区分已证结论、形式推导与有限观察；不补证关键定理，不代替独立审稿 | 读者、稿件和证据版本、可改范围、模型与档位、往返上限 |
| [`skills/pde-paper-layout`](./skills/pde-paper-layout/SKILL.md) | 科研论文写作与排版 | 参照数学论文组织证明、精简重复叙述、调整符号引入与公式分页，保留定理条件和编号，核对中英文版本 | 每次写作或改稿前先询问是否采用，未获同意不启用 |
| [`skills/math-paper-polishing`](./skills/math-paper-polishing/SKILL.md) | 数学论文润色与管控 | **数学论文去 AI 味、去防御性表述与交付前语言润色**：支持单段就地润色、两轮只读对抗质询加独立副本单次写权润色，附行间公式/标签/行内数学不变式复核与小数前导零清洗脚本 | 整稿委派模式确认底本与白名单 `.tex`、目标期刊、角色与模型/档位、质询轮数与停点；单段润色或纯脚本复核免问 |
| [`skills/math-paper-independent-review`](./skills/math-paper-independent-review/SKILL.md) | 数学论文独立审核 | **数学论文独立复核与终版封板（Stages 0–4）**：并行零剧透盲审、先列核心清单后对读源码裁定出 4 档指令单（仅实质分歧触发第三方盲审）、`N` 轮改后盲验，以及常驻 Stage 4 术语前人文献出处实证与去防御性语言清零 | 三角色槽位精确模型与档位（`R1/R2`、3A、`Arb`、`W`）、首轮单/双盲审、改后轮数 `N`、早停规则与标准运行包一次明认 |
| [`skills/lean-formalization-independent-audit`](./skills/lean-formalization-independent-audit/SKILL.md) | Lean 审核 | **Lean 4 分轨独立审核**：作者四门自检不代替独立审核；轨道 A 检查清单与依赖、隔离冷编译与形式规格实质、独立消费探针；轨道 B 对照原问题核实方向与反例。分轨裁定，未跑记 `NOT_RUN` | 轨道 A（代码三门）与轨道 B（方向/反例）模型与档位、目标快照与锁定工具链 |
| [`skills/lean-external-validation`](./skills/lean-external-validation/SKILL.md) | Lean 仓外验证 | 先冻结原题，再用独立下游项目检验公开接口；区分已知回归、留出题与库内审核 | 验收目标、角色与模型档位、轮数及停止条件、权限与构建预算、是否盲测 |
| [`skills/lean-block-protocol`](./skills/lean-block-protocol/SKILL.md) | Lean 工程 | **Lean 4 不可变分块证明与四门验收协议**：复制追加链、四门硬验收（0 error / 0 禁词 / 标准三公理 / 0 warning）、四件套归档与常见 Lean 4 / Mathlib 踩坑速查 | 项目根路径与锁定工具链 |
| [`skills/mathlib-lookup`](./skills/mathlib-lookup/SKILL.md) | Lean 检索 | **Mathlib 4 五步引理检索协议**：项目 grep → 本地 Mathlib grep → Loogle → LeanSearch → `exact?`/`apply?` + 强制 `#check` 签名与隐含前提核对 | — |
| [`skills/mathlib-pr-preparation`](./skills/mathlib-pr-preparation/SKILL.md) | Mathlib4 贡献准备 | 核对上游政策和模板，查重并判断是否值得提交，整理接口与构建清单；不代写评论、不推送或开 PR | 候选来源和许可、角色与模型档位、轮次和停点、权限与构建预算 |
| [`skills/teaching-notes`](./skills/teaching-notes/SKILL.md) | 教案与讲义 | **数学与理工科教案/讲义编写与审核**：按概念依赖排序，融合通俗说明、符号出处、验算手算例、完整推导与自检题，清零自造词与工作记录痕迹（支持编写 / 只读审核双模式） | 学习对象、学科教学标准、模式（编写/只读审核）及可选独立审核模型 |
| [`skills/seminar-deep-questioning`](./skills/seminar-deep-questioning/SKILL.md) | 精读与讨论班提问 | **数学精读与讨论班深度提问**：提炼八类追问维度（主线递进、符号与变量角色、定义/假设/推论身份与动机、零跳步依赖与定理对位、边界与反驳测试、原文溯源与防自造词、直观类比对位、问懂回写闭环），支持快问快答、讲前追问压测与提问卡三模式 | 讲前整节压测或委派独立审阅时确认底本范围与可选模型/档位；单次快问快答或只取提问卡免问 |
| [`skills/singular-perturbation-checklist`](./skills/singular-perturbation-checklist/SKILL.md) | PDE / ODE 专题 | **奇异摄动问题核查清单**（SP-01 至 SP-12）：小参数位置、层尺度、传输条件、一致误差及同一解的稳定性 | — |
| [`skills/asymptotic-expansion`](./skills/asymptotic-expansion/SKILL.md) | 奇异摄动专题 | 一维定常标量边值问题的层尺度、内外递推、逐阶匹配与复合近似；分开报告形式展开、残量与解误差 | 原方程、数据与参数范围、解支、截断阶和目标范数 |
| [`skills/singular-perturbation-barriers`](./skills/singular-perturbation-barriers/SKILL.md) | PDE 专题 | 一维奇异摄动 Dirichlet 问题的上下解构造、折点和通量条件；区分带内存在与给定解的一致误差估计 | 要构造带内解，还是估计给定解？ |
| [`skills/pde-transmission-problems`](./skills/pde-transmission-problems/SKILL.md) | PDE 专题 | 一维定常线性固定界面的公共迹、加权通量跳量、闭侧唯一性与弱比较；不外推至自由界面 | 界面位置、通量方向及权重、构造或比较目标 |
| [`skills/fourier-shell-averaging`](./skills/fourier-shell-averaging/SKILL.md) | PDE 频壳估计 | 用格点差排除壳内低频卷积，核算高频尾项和导数损失 | 周期域、谱变量、壳宽、系数正则性、目标阶 |
| [`skills/low-mode-secants`](./skills/low-mode-secants/SKILL.md) | PDE 低模观测 | 从解差能量推导历史估计，用归一化割线检验瞬时 Lipschitz 重构 | 轨道范围、同力条件、范数与固定投影 |
| [`skills/parabolic-schur-reduction`](./skills/parabolic-schur-reduction/SKILL.md) | 抛物方程消元 | 全轴双向 Green 算子、共振带 Schur 补与原方程回代 | 时间域、谱移、扰动的定义域与范数 |
| [`skills/time-window-residuals`](./skills/time-window-residuals/SKILL.md) | 抛物方程残差 | 用滑动正弦截断从有限窗下界扣除导数代价，分别检查正向与伴随 | 窗长、端点条件、起点覆盖、是否要求满射 |
| [`skills/semigroup-exponential-tracking`](./skills/semigroup-exponential-tracking/SKILL.md) | PDE 长期动力学 | 用原半群像集检验晚时比较点是否能产生零时跟踪轨道 | 原方程、初值集、候选集合、速率与常数量词 |
| [`skills/quasi-stability-method`](./skills/quasi-stability-method/SKILL.md) | PDE 专题 | **耗散 PDE 拟稳定性方法分析指南**（基于 Chueshov–Fastovska–Ryzhkova 2019 综述）：吸收集、轨道差估计、紧半范数、吸引子有限维性、指数吸引与正则性分结论核查（含 von Karman 板案例） | — |
| [`skills/asymptotic-boundary-control`](./skills/asymptotic-boundary-control/SKILL.md) | PDE 专题 | **间断反应–对流–扩散方程渐近边界控制指南**：条件 1–4 核对、分段外解与过渡层拼接 $H_0$、右边界约化反求 $h_0[g]$ 与常对流代数校验脚本（严格区分给定界面位置 $x_0(t)$ 与界面解值 $p(t,\varepsilon)$） | — |

---

## 快速安装

任选以下方式之一（支持全套安装或仅拷贝所需单个子目录；按需引用其他 Skill 时保留相邻目录结构，或由主控提供获准的必要正文）：

### 方式 1：安装到单个项目（推荐，不影响其他项目）
```bash
git clone https://github.com/xzx-yyds/math-research-skills.git /tmp/math-research-skills
mkdir -p .agents/skills
cp -R /tmp/math-research-skills/skills/* .agents/skills/
```

### 方式 2：安装到本机用户级全局技能目录
```bash
git clone https://github.com/xzx-yyds/math-research-skills.git ~/.local/share/math-research-skills
mkdir -p ~/.agents/skills
for d in ~/.local/share/math-research-skills/skills/*; do
  ln -sfn "$d" ~/.agents/skills/"$(basename "$d")"
done
```

### 算例与复跑

- [同壳的两种频移](./skills/fourier-shell-averaging/examples/shell.md)：为什么轴向低频被滤掉，斜向低频却保留？
- [低模与短弦](./skills/low-mode-secants/examples/secants.md)：各阶范数有界，为什么固定投影仍可能漏掉整条割线？
- [共振带反馈](./skills/parabolic-schur-reduction/examples/feedback.md)：带外反馈和带外源项分别改变什么？
- [有限窗正下界](./skills/time-window-residuals/examples/heat.md)：在共振与非共振热模态上精确扣除截断代价。
- [热方程的跟踪初值](./skills/semigroup-exponential-tracking/examples/phase.md)：晚时代表为什么未必能回传到初始时刻？
- [难题探索提问卡](./skills/explore-hard-problems/cheatsheet.md)：从有限时间有界到全时间统一估计，比较延长检验与寻找统一递推界的用途。
- [讨论班深度提问卡](./skills/seminar-deep-questioning/cheatsheet.md)：双底本快问快答与讲前压测提示词、14 种情境追问路由表，以及围绕有限维投影截断的六步连环追问范例。

- [匹配渐近展开](./skills/asymptotic-expansion/examples/matched.md)：双端层、右端层与固定界面层。手算精确误差，脚本抽查有限样点并检测错误方向。
- [数学论文改写](./skills/math-paper-writing/examples/residual.md)：按文末步骤复算等号例，核对二阶误差所需的附加条件。写作自查不是独立审稿。
- [数学论文去 AI 味与去防御润色模式库](./skills/math-paper-polishing/references/anti-ai-and-defensive-patterns.md)及[质询与交接模板](./skills/math-paper-polishing/references/interrogation-and-handoff-templates.md)：常见病灶前后对照、防御性表述留/拦矩阵、两轮只读质询与副本交接模板，以及[不变式复核脚本](./skills/math-paper-polishing/scripts/verify_polish_invariants.py)与[小数前导零清洗脚本](./skills/math-paper-polishing/scripts/normalize_decimals.py)。
- [Mathlib4 查重](./skills/mathlib-pr-preparation/examples/duplicate.md)：按例中只读命令核对 `Nat.Prime.odd_of_ne_two` 和讨论记录，复用现有声明，不提交别名。使用前重查[官方依据](./skills/mathlib-pr-preparation/references/upstream.md)。
- [上下解手算例](./skills/singular-perturbation-barriers/examples/dirichlet.md)：两端层误差、小残量但误差不小的反例，以及通量跳量修正。
- [固定界面算例](./skills/pde-transmission-problems/examples/jump.md)：中点夹逼、非对称区间与错误通量方向。
- [Lean 仓外已知回归](./skills/lean-external-validation/examples/README.md)：非零跳量的存在与闭侧唯一性，以及两组斜率的残差。按[下游步骤](./skills/lean-external-validation/references/consumer.md)另备匹配工具链、依赖和下游锁；不作为新盲题。探针未形式化证明公共迹的数值。

在仓库根目录运行结构自检和九个示例脚本（Python 3 标准库，勿开启优化）：

```bash
python3 -B scripts/validate_repo.py
python3 -B skills/fourier-shell-averaging/scripts/check_example.py
python3 -B skills/low-mode-secants/scripts/check_example.py
python3 -B skills/parabolic-schur-reduction/scripts/check_example.py
python3 -B skills/time-window-residuals/scripts/check_example.py
python3 -B skills/semigroup-exponential-tracking/scripts/check_example.py
python3 -B skills/asymptotic-expansion/scripts/check_examples.py
python3 -B skills/asymptotic-boundary-control/scripts/check_example.py
python3 -B skills/pde-transmission-problems/scripts/check_example.py
python3 -B skills/lean-external-validation/examples/check_witness.py
```

这些命令不运行 Lean，也不证明一般 PDE 结论或参数一致估计。

---

## 许可协议

本仓库中的 Skill 指令、模板与校验脚本采用 [MIT License](./LICENSE)。专题方法笔记中引用的公开学术论文与教材版权归原作者及出版机构所有，本仓库不含任何受版权保护的第三方 PDF 原件。
