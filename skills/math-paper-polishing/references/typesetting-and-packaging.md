# 机械格式清洗与期刊独立排版收口指南

语言润色定稿后，若还需处理纯格式清洗（如补齐小数前导零）或把双语构建稿拆分为投稿级单语 LaTeX 源码，**必须把这两步拆成独立的确定性脚本版本**（例如 `v5` → `v5.1` 格式清洗 → `v5.2` 独立排版），不要与语言润色混在同一次大模型编辑中。

---

## 一、纯格式微调用确定性脚本（示例：小数前导零归一化）

草稿或计算笔记转写常残留 `.17`、`-.02`、`(.5)` 等无前导零写法。手改或让大模型改既耗时又容易误伤数字；应使用 [normalize_decimals.py](../scripts/normalize_decimals.py) 批量处理：

1. 从上一冻结版复制目录，先核对上一版 `SHA256SUMS` 与配套附件未变；
2. 先运行 `--dry-run --diff-out decimal.diff`，逐行抽检预览差异，确认未误改参考文献、DOI、URL、标签或命令参数；
3. 运行 `--apply --diff-out decimal.diff` 写入，确认文件长度增长精确等于替换次数，且正文不再残留 `(?<![0-9.])\.(?=[0-9])`；
4. 重新编译并核对日志零告警、标签和引用编号与前版一致。

---

## 二、剥离双语宏，拆分为期刊独立单语源码包

撰写与审校阶段使用 `\bi{中文}{English}` 双语单源稿可确保中英逐句同步，但正式投稿或外发审阅时应剥离构建宏，生成互不依赖、无私有开关的干净单语源码：

### 推荐排版规范对照

| 项目 | 中文版（`zh/main_zh.tex`） | 英文版（`en/main_en.tex`） |
|---|---|---|
| 文档类 | `ctexart`（11pt, A4） | `amsart`（11pt, `reqno` 右侧式号, Letter） |
| 页边距 | `2.5cm` | `1in` |
| 编译链 | `latexmk -norc -xelatex -interaction=nonstopmode -halt-on-error main_zh.tex` | `latexmk -norc -pdf -interaction=nonstopmode -halt-on-error main_en.tex` |
| 文献格式 | 独立 `refs.bib` + `\bibliographystyle{plain}` + 附带 `.bbl` | 独立 `refs.bib` + `\bibliographystyle{amsplain}` + 附带 `.bbl` |
| 元数据 | 首页列关键词与对应本课题的 2020 MSC 分类（**严禁误沿排版样稿的旧 MSC 或旧文献**） | `\subjclass[2020]{...}` 与 `\keywords{...}`（逗号分隔、去末尾句号） |
| 源码洁净度 | 无 `\bi{`、无残留 `\input{`（合并为单主文件）、无私有编译开关 | 同左，且经正则确认全文无任何 CJK 字符（`[\u4e00-\u9fff]`） |

---

## 三、交付前机械校验清单

打包（单语源码 `.tar.gz` 与完整归档 `.zip`）前，以脚本一次性断言以下全部条件：

1. **正文逐字保真**：从单语源码剥离导言与题录后，标题、摘要、关键词与正文区段与上一格式版展开结果逐字符一致；无残留裸小数。
2. **结构与编号一致**：公式环境数、证明环境数、全部 `\newlabel` 与 `\bibcite` 编号映射在上一版、本版主编译与洁净临时目录重建间完全一致；所有题录 URL 数量与内容匹配。
3. **编译与 BibTeX 零告警**：主构建、洁净目录重建与 `clean` 构建的 `.log` 无 `Warning / Missing character / Overfull / Underfull / ^!`，`.blg` 无 `Warning-- / error message`。
4. **PDF 渲染与文本核验**：
   - `pdftotext -layout` 与洁净重建结果逐字节一致；
   - 无 `??`、无替换字符 `\ufffd`、无近空白孤页；
   - `pdfinfo` 纸张尺寸符合目标版式（A4 vs Letter）；
   - `pdffonts` 显示全部字体已嵌入（`emb = yes`）；
   - 英文 PDF 无任何中文字符。
5. **归档完整性**：
   - 每个单语源包 `.tar.gz` 仅含 `main_<lang>.tex`、`refs.bib`、`main_<lang>.bbl`，可在空白目录独立编通；
   - 配套算术/程序附件逐文件 SHA-256 与前版一致，不与排版源码混杂；
   - 生成顶层 `SHA256SUMS` 并用 `zipfile.testzip()` 逐件核对内容一致。
6. **验收边界声明**：在 `README.md` 明确写清“本版为排版修订版，未作新的数学证明审稿；前版的数学验收结论不自动适用于后续版本”。
