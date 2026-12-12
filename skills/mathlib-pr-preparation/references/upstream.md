# 核查上游，而不是记住某次的命令

**核查日期：2026-12-12 UTC。** 下列版本经 `gh api` 读取默认分支和相应文件。官方站点按其发布源码核查，未验证线上渲染与部署同步。日期和提交只用于重现，不是下次贡献的默认基线。

## 从仓库找到规则

- `leanprover-community/mathlib4`，`master`，`6b0789bdeca4439e9192d3df66ab39fc02d7494d`。[贡献入口](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/.github/CONTRIBUTING.md)只指向社区指南；[PR 模板](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/.github/PULL_REQUEST_TEMPLATE.md)规定提交消息、移动、删除、署名和依赖的位置。模板未列 AI 条款不表示可以忽略指南。[评论标签工作流](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/.github/workflows/labels_from_comment.yml#L32)实际列有 `LLM-generated`。
- 贡献入口的[旧站跳转页](https://github.com/leanprover-community/leanprover-community.github.io/blob/2cda5e2e0a90e07208622abee6290b39831702e8/templates/contribute/index.html)将读者引至 [mathlib.org](https://mathlib.org/contribute/index.html)。[站点仓库说明](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/README.md)确认来源为 `leanprover-community/mathlib-landing`，本次 `main` 为 `a5e3090b50b79cd15ab8074d93b65fdae25f2ec1`。

| 官方指南源码 | 核查点 |
|---|---|
| [贡献范围与 Use of AI](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/index.md#L61-L76)、[社区规范](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/community_guidelines.md#L8-L19) | 人的理解和责任、工具与用途披露、实质生成时的标签、GitHub 和 Zulip 评论限制。不能把其他仓库的标记建议套在 Mathlib4 上。 |
| [贡献步骤与生命周期](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/how-to-contribute.md)、[标题与描述](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/commit.md) | fork 与目标分支、小而自足的变更、标签、评审后的历史、标题类型和页脚。 |
| [价值与取舍](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/values.md)、[评审指南](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/pr-review.md) | 假设、通用性、重复、放置位置、接口、自动化与维护成本。 |
| [风格](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/style.md)、[命名](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/naming.md)、[文档](https://github.com/leanprover-community/mathlib-landing/blob/a5e3090b50b79cd15ab8074d93b65fdae25f2ec1/community/templates/contribute/doc.md) | 头部和导入分组、行长、声明命名与例外、英文说明和引用。 |

## 构建命令从哪里来

[README](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/README.md#contributing)列出模块构建、全库构建、测试和新增文件时更新导入汇总。[Lake 配置](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/lakefile.lean)定义编译选项、测试和 lint 驱动、`mk_all` 与 `lint-style`；[文本检查实现](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/scripts/lint-style.lean)和[构建工作流](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/.github/workflows/build_template.yml)区分风格检查、`mk_all --check`、测试与 `lake lint`。本地清单不复制完整 CI 环境。

[工具链](https://github.com/leanprover-community/mathlib4/blob/6b0789bdeca4439e9192d3df66ab39fc02d7494d/lean-toolchain)为 `leanprover/lean4:v4.37.0-rc2`；[该版本 Lake 帮助源码](https://github.com/leanprover/lean4/blob/97c12b4b3a30da846df0acb6ea9bedffa21428ea/src/lake/Lake/CLI/Help.lean#L950-L1026)说明 `lake env` 和 `lake env lean`。只核实依据，未在该工具链运行构建或探针。

## 每次使用重新核对

在可读取公开仓库的 Bash 与 GitHub CLI 中运行。先核对入口和跳转；如果站点、仓库或文件位置已变，停止沿用旧路径，改从新入口追踪。下面的子 shell 只读 GitHub，任何请求失败即退出。逐项阅读输出，不要只记录命令成功。

```bash
(
  set -eu
  date -u '+%F'
  for project in mathlib4 leanprover-community.github.io mathlib-landing; do
    repo=leanprover-community/$project
    branch=$(gh api "repos/$repo" --jq '.default_branch')
    rev=$(gh api "repos/$repo/commits/$branch" --jq '.sha')
    printf '%s %s %s\n' "$repo" "$branch" "$rev"
    case $project in
      mathlib4) set -- .github/CONTRIBUTING.md .github/PULL_REQUEST_TEMPLATE.md \
        CODE_OF_CONDUCT.md README.md lean-toolchain lakefile.lean scripts/lint-style.lean \
        .github/workflows/labels_from_comment.yml .github/workflows/build_template.yml ;;
      leanprover-community.github.io) set -- templates/contribute/index.html ;;
      mathlib-landing) set -- README.md community/templates/community_guidelines.md \
        community/templates/contribute/{index,how-to-contribute,commit,values,pr-review,style,naming,doc}.md ;;
    esac
    for file do
      printf '\nhttps://github.com/%s/blob/%s/%s\n' "$repo" "$rev" "$file"
      gh api "repos/$repo/contents/$file?ref=$rev" -H 'Accept: application/vnd.github.raw+json'
    done
  done
)
```

另查默认分支的根目录、`.github/` 和工作流列表，防止漏掉新政策或替代模板。确认使用的 Lean 版本与构建依据仍匹配，再回到[提交前检查](../SKILL.md)。
