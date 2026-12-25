---
name: math-paper-polishing
description: "用于数学与理论研究论文（中英文或双语 LaTeX 成稿）的去 AI 味、去防御性表述、术语对齐与交付前语言润色及流程管控。支持单段就地润色、两轮只读对抗质询加独立副本单次写权润色，以及行间公式/标签/行内数学不变式脚本复核与小数格式清洗。仅在数学论证已基本定型后使用；不替代从零写稿（用 math-paper-writing）、独立数学盲审（用 math-paper-independent-review）、通用散文润色（用 humanizer-zh）或教案编写（用 teaching-notes）。"
---

# 数学论文去 AI 味与去防御性润色规范

本技能面向已具备完整论证与公式的数学及理论研究论文（JDE、SIMA、JDDE、IUMJ 等期刊风格，兼容中文、英文及 `\bi{zh}{en}` 双语 LaTeX 源稿）。目标是用最少且准确的文字说清必要推理，清除大模型生成痕迹与冗余防御性表述，同时通过流程隔离与机械校验防止润色引入数学漂移。

本技能不授予工具、文件或派发权限；若采用独立写手窗口（模式 B），遵循**提问式模型选择**，不预设固定模型、推理档位或轮数，开工前须向用户逐项确认。

## 五条硬纪律

1. **先定数学，再做语言。** 证明骨架、记号与主要估计未收敛前不启动整稿文风润色；润色过程中发现真正逻辑缺口或疑似错误，保留原文并在交付时单列说明，**严禁借润色之名偷偷补证、增删假设或放宽结论**。
2. **证明与公式优先，就地消歧不添字母。** 保留全部行间公式、定义假设集合、常数、量词、边界与数学范围；补清省略衔接时只复用已有记号，不新增非必要字母，不把紧凑证明扩写成教材讲义。
3. **保留数学精确限定，拦下防御性废话。** 凡改变命题真值或适用范围的条件必须留在定理与证明中；凡只为预防审稿人挑刺而写的空泛免责、降级类名、旁支辩护或未证否定断言，一律删除或挡在稿外。
4. **术语以原据为锚，停止同义词轮换。** 同一概念全文锁定同一表述；术语译法优先核对本文引文原文与配套代码，无中文原据时采用中性译法，不凭语感断言“学界通行标准”。
5. **版本隔离与机械复核，验收状态不自动顺延。** 整稿润色必须在独立副本中执行，先锁 SHA-256 基线，交回后用脚本核验公式/标签/结构不变并逐条人审行内数学变更。语言修订版与排版版**不自动继承**前版的数学审稿验收标签。

---

## 工作模式选择

按当前任务范围选定模式，不把重型整稿流程套在单段润色上：

| 场景 | 模式 | 执行内容 |
|---|---|---|
| 润色或诊断某一段、某一节、摘要或标题 | **模式 A：局部润色 / 只读诊断** | 读取 [防 AI 味与去防御模式库](references/anti-ai-and-defensive-patterns.md)，按“去工作记录简写 → 统一术语 → 拆电报体缩略词 → 校主语指代 → 删防御废话”处理；默认只改文字不改公式；用户只要求审阅时不写文件。 |
| 整稿（多 `.tex` 或双语长稿）正式润色，或委派独立写手窗口改稿 | **模式 B：整稿受控润色（六步 SOP）** | 开工前先确认边界与模型配置，再按下方“整稿六步 SOP”执行；从 [质询与交接模板](references/interrogation-and-handoff-templates.md) 取用 `Q1`、`Q2`、`W1` 模板，并以配套脚本完成交回核验。 |
| 已完成润色，需做公式/标签不变式复核、小数前导零清洗或拆分单语期刊源码 | **模式 C：机械复核与排版收口** | 运行 [verify_polish_invariants.py](scripts/verify_polish_invariants.py) 与 [normalize_decimals.py](scripts/normalize_decimals.py)，并按 [排版与交付收口指南](references/typesetting-and-packaging.md) 校验日志与源包。 |

---

## 模式 B：整稿受控润色六步 SOP

### 第 1 步：确认边界与锁定底本
动手前向用户确认四项信息（当前会话已明确的直接沿用，只补缺项）：
- 底本路径与基线清单（先固定 `SHA256SUMS`）；
- 目标期刊与读者定位（如 JDE / SIMA / JDDE 紧凑研究论文）；
- 允许修改的白名单文件（仅正文 `.tex`，排除入口文件、参考文献、计算脚本与证据目录）；
- 角色分工、写手模型与推理档位、只读质询轮数上限及停止条件（不预设默认模型）。

### 第 2 步：第一轮只读质询（Q1）
不授予任何写权。让写手基于白名单 `.tex`、已编译 PDF 及引文原文独立判断：
1. 全文哪些处**必须改**（区分数学疑点与纯语言问题）；
2. 哪些看似常见的修改建议反而**应舍弃**（防过度扩写与防为改而改）。
模板见 [质询与交接模板](references/interrogation-and-handoff-templates.md)。

### 第 3 步：第二轮主控反驳与三栏收口（Q2）
仍保持只读。主控对首轮意见逐条核实与反驳——重点排查四类偏差：
- **过度防御或新造类名**（如把全局正向不变流形误降级为“局部正向不变”、另造保护性新词、另开旁支议题）；
- **未证否定断言**（如顺手写出“原方程无法构造整图”“跟踪常数必然无界”等无证明支撑的绝对否定）；
- **漏检实物引发的误删建议**（对照真实文件路径、源码行号与哈希验真，防止误删附录或算术说明）；
- **无原据的术语断言**（要求给出引文页码/定义号，或退回中性译法）。

要求写手对每条反驳明确表态 **「维持 / 限定 / 撤回」**，输出**三栏收口清单**：（一）必须保留的数学限定与核心证明链；（二）获准执行的纯文字与就地消歧项；（三）撤回或超出授权禁止入稿项。

### 第 4 步：独立副本单次写权润色（W1）
- 从已冻结底本完整复制新版本目录（如 `v4/` → `v5/`），生成白名单文件基线哈希（`baseline.sha256`）。
- 仅向写手开放白名单 `.tex` 写权；**禁止修改底本、禁止新建文件、禁止改动入口/文献/脚本、禁止自行编译**。
- 写手开工前必须核对 `shasum -a 256 -c baseline.sha256`，完工后回报所有修改文件 SHA-256 与修改摘要，并显式声明**“已停写，交回写权”**。

### 第 5 步：冻结原始交回件 + 主控逐句复核 + 脚本机械硬检
写权收回后，按顺序执行三道关：
1. **留档冻结**：确认写手已停写且无残留写入，核对交回哈希，将未改动的交回 `.tex` 完整备份至 `evidence/returned/`。
2. **主控逐句复核**：通读 `baseline` vs `returned` 差异，重点抓写手新引入的“二次损伤”（标量与集合/邻域类型错配、顺手删掉衰减率等定量细节、中文指代不清），将主控修正单独留档为 `after-return.diff`。
3. **机械不变式校验**：运行 `scripts/verify_polish_invariants.py`，硬检行间公式、受保护环境（如 `defn`、`thebibliography`、`tabular`）、环境/标签/引用序列、括号与数学定界符平衡、文件白名单与编译日志；随后人工逐条核阅脚本导出的 `inline-changes.txt`（所有行内 `$...$` 变更），确认无新增假设或字母。

### 第 6 步：机械格式清洗与期刊独立排版
- **格式类微调与语言润色分版执行**：小数前导零补齐（`.17` → `0.17`）交给确定性脚本 `scripts/normalize_decimals.py`，单独留档 `decimal.diff`，不让大模型手改数字。
- **独立投稿打包**：若为双语 `\bi{zh}{en}` 源码，按 [排版与交付收口指南](references/typesetting-and-packaging.md) 拆分为互不依赖的单语期刊源包（如中文 `ctexart`、英文 `amsart`），校验空告警编译、字体嵌入与重建一致性。

---

## 核心去 AI 味与去防御检查要点（速查）

完整分类、前后原文对照及边界判据见 [防 AI 味与去防御模式库](references/anti-ai-and-defensive-patterns.md)。润色时按以下顺序过滤：

1. **清草稿与过程痕迹**：删内部计算代号（如矩阵块简称“低行”）、删“本版新增/为回应上轮审稿”等工作记录语，不让原题面、台账或审稿记录泄入正文。
2. **锁术语、禁轮换**：全稿按引文原文锁定一套术语（如区分二维波矢 `wavevector`、单分量波数 `wavenumber`、Fourier 模 `mode`；统一 `\alpha/\omega-极限集`、`正时间光滑化`、`准备方程`），不靠换近义词制造变化。
3. **拆中文电报体缩略词**：把过度压缩的自造 2–4 字短词（如“初片、末片根、末时、余时、最近圆点、首单位时间、同时取小”）还原为正常数学短语。
4. **校主语、指代与专业搭配**：修拟人主语（“端面指入”→“端面上流指入”）、修标量与集合类型错配、修模糊翻译（`prefactor`→`constant`、`autonomous force`→`time-independent forcing`、`two orders`→`two bilinear orderings`、`J is skew`→`J is skew-symmetric`）。
5. **去防御、留事实**：用一句平直陈述说清前提与不宣称的范围（“以下论证将这些估计作为前提，不给出阈值 $\varepsilon_*$ 的显式数值，也不涉及一般时变外力”），不道歉、不铺垫、不造降级新类名、不写未证否定断言。

---

## 配套校验与清洗脚本

两个脚本均为纯 Python 3 标准库实现，无外部依赖：

### 1. 润色不变式与构建复核：[verify_polish_invariants.py](scripts/verify_polish_invariants.py)
```bash
# 基本对比：检查白名单、行间公式、标签/环境/引用序列、受保护环境并导出行内数学差异
python3 -B scripts/verify_polish_invariants.py \
  --baseline path/to/v4 \
  --polished path/to/v5 \
  --returned path/to/v5/evidence/returned \
  --allow-edit paper.tex sec2.tex sec3.tex sec4.tex appendix.tex \
  --protect-env defn \
  --bilingual-macro bi \
  --diff-out path/to/v5/evidence/revision.diff \
  --after-return-diff path/to/v5/evidence/after-return.diff \
  --inline-out path/to/v5/evidence/inline-changes.txt \
  --check-log path/to/v5/build/zh/main.log path/to/v5/build/en/main.log \
  --check-pdf path/to/v5/main-zh.pdf \
  --no-cjk-pdf path/to/v5/main-en.pdf
```

### 2. 正文小数前导零安全清洗：[normalize_decimals.py](scripts/normalize_decimals.py)
```bash
# 先 dry-run 预览全部改动并输出 diff（默认跳过参考文献、URL、标签、命令参数、注释）
python3 -B scripts/normalize_decimals.py path/to/v5.1 --dry-run --diff-out decimal.diff

# 确认无误后执行就地写入
python3 -B scripts/normalize_decimals.py path/to/v5.1 --apply --diff-out decimal.diff
```

---

## 交付前核对清单

- [ ] 全部行间公式、受保护定义/定理环境、文献表、表格与非白名单附件经脚本核对逐字符不变（或每处变更均有明确授权）。
- [ ] `inline-changes.txt` 已逐条人工审阅：未偷偷新增假设、未新增非必要字母、未改变全称/存在量词或常数依赖。
- [ ] 已排查写手引入的二次损伤：无标量/邻域类型错配，无误删定量衰减率或关键条件。
- [ ] 无内部草稿简写、无同义词轮换、无中文电报体缩略词、无冗余防御声明或未证否定断言。
- [ ] 若已编译：日志无 `Warning / Missing character / Overfull / Underfull / ^!`，PDF 无 `??` 或缺字，英文 PDF 无残留中文字符，字体全部嵌入。
- [ ] 在修订说明或 `README` 中如实注明：**本次为语言/排版修订版，不自动继承前版的数学审稿验收结论**。
