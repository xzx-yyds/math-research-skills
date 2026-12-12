# 不提交：不等于 2 的自然数素数是奇数

候选：给定 `p : ℕ`、`hp : p.Prime`、`h : p ≠ 2`，返回 `Odd p`。设想为它增加一个别名。先判断是否真缺接口，再考虑编译或改库。

## 1. 固定版本复核（只读）

按[版本记录](../references/upstream.md)，2026-12-12 UTC 的主线核查点如下。Bash 需要已可用的 `gh` 与 `grep`。用固定 SHA 重放历史证据；要判断今天的主线，请再用刚核实的默认分支 SHA 复跑。

```bash
(
  set -euo pipefail
  rev=6b0789bdeca4439e9192d3df66ab39fc02d7494d
  file=Mathlib/Data/Nat/Prime/Basic.lean
  gh api "repos/leanprover-community/mathlib4/contents/$file?ref=$rev" \
    -H 'Accept: application/vnd.github.raw+json' |
    grep -nE '^(public section|namespace Nat|theorem Prime\.(eq_two_or_odd|odd_of_ne_two|even_sub_one)|.*hp\.odd_of_ne_two )'
)
```

[源文件第 23–26 行](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/Mathlib/Data/Nat/Prime/Basic.lean#L23-L26)给出公开范围和命名空间；[第 106–110 行](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/Mathlib/Data/Nat/Prime/Basic.lean#L106-L110)已有 `Nat.Prime.odd_of_ne_two`，隐含的 `p`、两个前提和 `Odd p` 完全吻合，下一条定理还实际使用了 `hp.odd_of_ne_two h2`。相近的 [第 44–49 行](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/Mathlib/Data/Nat/Prime/Basic.lean#L44-L49)返回析取，且不带撇的版本右支是 `p % 2 = 1`，不可只看名称认定同型。

## 2. 对照在审和关闭记录（只读，结果会变）

下列约三个月窗口只是示范。新任务替换日期和关键词。`search/issues` 的关闭查询同时涵盖 issue 和 PR；开放 PR 不排除草稿。查询的是索引文本，不能覆盖所有代码差异和行内讨论。

```bash
(
  set -eu
  for term in '"odd_of_ne_two"' '"Nat.Prime" odd'; do
    for scope in 'is:pr is:open' 'is:issue is:open' 'is:closed closed:2026-09-12..2026-12-12'; do
      q="repo:leanprover-community/mathlib4 in:title,body,comments $scope $term"
      printf '%s\n' "$q"
      gh api -X GET search/issues -f q="$q" --paginate \
        --jq '[.total_count,.incomplete_results, (.items[]|[.number,.title,.html_url])]'
    done
  done
)
```

在上述核查日，精确词在开放 PR 和所选关闭窗口均为 0；组合词返回开放 PR [#44427](https://github.com/leanprover-community/mathlib4/pull/44427)、[#44926](https://github.com/leanprover-community/mathlib4/pull/44926)，以及关闭的 [#44836](https://github.com/leanprover-community/mathlib4/pull/44836)、[#44370](https://github.com/leanprover-community/mathlib4/pull/44370)。例如 #44427 改的是 `Squarefree` 自动化，补丁使用 `hp.eq_two_or_odd`；#44836 主题为勒让德符号，标题带 Bors 合入标记。两者都不是判定重复的依据。若结果不全、页数超限或搜索报错，缩小时间窗分查，保留未核实部分。

逐条核对时，可把 `id` 改为其他真实编号；还应查看完整评审上下文，缺失补丁不能当作空白改动。

```bash
(
  set -eu
  id=44427
  repo=repos/leanprover-community/mathlib4
  gh api "$repo/pulls/$id" --jq '[.state,.title,.body,.head.sha]'
  gh api --paginate "$repo/pulls/$id/files?per_page=100" --jq '.[]|[.filename,.patch]'
  gh api --paginate "$repo/issues/$id/comments?per_page=100" --jq '.[]|[.html_url,.body]'
  gh api --paginate "$repo/pulls/$id/comments?per_page=100" --jq '.[]|[.html_url,.body]'
)
```

## 3. 可选独立调用

经许可，在与上述版本匹配且依赖就绪的独立工作区中备好 `Probe.lean`，不加入提交：

```lean
import Mathlib.Data.Nat.Prime.Basic

#check @Nat.Prime.odd_of_ne_two
#print axioms Nat.Prime.odd_of_ne_two

example {p : ℕ} (hp : p.Prime) (h : p ≠ 2) : Odd p :=
  hp.odd_of_ne_two h
```

在该工作区根目录依次运行 `lake build Mathlib.Data.Nat.Prime.Basic` 和 `lake env lean Probe.lean`。核对是否恰好使用原假设、无额外实例需求并成功编译；去掉 `p ≠ 2` 则 `p = 2` 是反例。

**决定：复用，不提交别名。** 已核实公开声明与库内调用。未在本例执行 Lean 编译、linter 或 CI；源码查重与编译结论分开记录。即使以后搜索结果数变化，仍应以目标版本的声明和可用性为准。
