# 可移植的 Lake 下游复跑

适用对象是提供公开 Git 发行版的 Lean 4 库。以下为 POSIX 终端命令，要求已有 Git、匹配的 Lean/Lake 和 Python 3。示例命令针对支持 `--offline` 的 Lake；其他版本先核其帮助与等价行为。封题后才选入口。本页不含测试题、参考答案或特定库名。

范围依据：[公开技能说明](https://github.com/xzx-yyds/math-research-skills/blob/471fbbf642dc4f98980ddf36f4410ef96abc9920/README.md)区分引理检索、证明工程和独立审核；[独立审核协议](https://github.com/xzx-yyds/math-research-skills/blob/471fbbf642dc4f98980ddf36f4410ef96abc9920/skills/lean-formalization-independent-audit/SKILL.md)中的冷编译、形式规格与方向核验另有要求。此处只检验原题在下游的实际使用，不替代这些审核，也不在审核环境建锁。具体库的公开版本依据与回归材料一同保存，不纳入盲题输入。

## 一次性准备

1. 在获准、与待测仓及其父项目无关的位置建立空项目。仅放入 `lean-toolchain`、`lakefile.toml`、`Probe.lean`，以及复跑时已有的下游 `lake-manifest.json`。拒绝符号链接越界、同名模块、本地 `.olean`、其他配置和来源不明的 `.lake`。审查依赖的配置、钩子与构建权限；离线参数不是执行沙箱。
2. 工具链按发行版精确固定；TOML 写唯一的下游包名及 `[[require]]` 的 `name`、`git`、完整 `rev`，不用 `path`、分支或浮动标签。预先记录可信发行版的传递依赖表；缺锁时先确定获准的解析基线，不能事后把未知来源视为可信。不要将库本身的 manifest 当作消费者的 manifest。
3. 下列命令从下游根目录逐条执行。使用干净终端和受控 `PATH`，停用额外包覆盖、Git 地址重写和外部构建目录。每步保留原始输出、退出码和工作目录；失败立即停止该路线，不用管道尾命令的成功覆盖前一步失败。

```sh
unset LEAN_PATH LEAN_SRC_PATH LEAN_SYSROOT LEAN_TOOLCHAIN ELAN_TOOLCHAIN LAKE_PACKAGES_DIR
export MATHLIB_NO_CACHE_ON_UPDATE=1
pwd -P
command -v lean
command -v lake
lean --version
lake --version
lean --print-prefix
```

未获准下载时须提前具备工具链；工具链管理器本身可能联网。仅在**首次建锁、已批准联网和执行依赖配置**时，在该新下游运行一次：

```sh
lake update
```

重新核对工具链及 TOML 未变、保存新锁。已有验收锁时**跳过更新**，在全新的下游恢复已核验的 Git 包和允许的缓存；不得把上一次探针的产物带入。准备不足就报环境阻塞，不在库仓更新或清理。

## 来源检查与复跑

```sh
python3 -B -m json.tool lake-manifest.json
python3 -B -c 'import hashlib,pathlib,sys; [print(hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest(),f) for f in sys.argv[1:]]' lean-toolchain lakefile.toml lake-manifest.json Probe.lean
```

逐包比对下游锁与冻结表：顶层库一项加其全部传递包，核对集合、`type = git`、包名、URL、子目录、完整解析 `rev`（不是 `inputRev`）。任何新增、缺失、重复、路径型或偏离修订的包都须先解释、重建或停报。对每一项，在终端把 `PKG` 设为该项实际目录后运行：

```sh
(cd "${PKG:?}" && pwd -P)
git -C "$PKG" rev-parse --show-toplevel
git -C "$PKG" remote get-url origin
git -C "$PKG" rev-parse HEAD
git -C "$PKG" status --porcelain --untracked-files=all
```

确认是真实独立检出、根在下游约定包目录内、远端和 HEAD 与预期一致、无改动或额外源码。`git status` 不覆盖忽略文件。只接受新构建或有可核验出处、版本与摘要的缓存；不得从作者工作区拷入构建产物。缓存来源未证时不能判通过。

把 `MODULE` 设为公开导入模块的完整名称；多模块逐一准备。先核对允许的构建成本，未授权不构建。以下以已备齐离线输入为条件：

```sh
lake --offline env lean --version
lake --offline env printenv LEAN_PATH
lake --offline build "+${MODULE:?}"
lake --offline env lean --deps Probe.lean
lake --offline env lean -DwarningAsError=true Probe.lean
```

- 逐项解析实际搜索根与 `--deps` 报出的直接依赖路径，核查实际导入来自锁定包的构建目录或匹配的工具链，无同名遮蔽、越界链接、外部工程和私有模块。直接依赖列表不证明传递来源；同时核对传递包清单、构建记录及缓存。无法确认的标证据不足。
- `Probe.lean` 应包含原目标的显式定理及库调用，输出所用签名、最终声明及其 `#print axioms`，不能只做名字检查。保存完整输出并人工核对类型、见证、负例、警告和公理，不能单看退出码。重算输入摘要，比较锁和源码，复核包状态。若要求从零重建，缓存复跑不等价。
- 保存可分发输入、复跑步骤和脱敏摘要；完整路径日志留在获准证据区。二次复跑从冻结的**下游**输入重新开始，记录差异。无复跑证据不称已复现。
