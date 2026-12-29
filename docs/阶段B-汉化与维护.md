# BibDesk-CN 1.9.14（6124）简体中文预览

## 交付范围

工作副本在 work/bibdesk。相对原始审计树只增加 zh-Hans.lproj 和工程中的语言及资源引用。源码目录仍为审计子集。没有更改 Objective-C、XIB、文献存储、导入导出、快捷键或原语言资源。帮助书、ReadMe.rtf、Credits.rtf、第三方组件沿用原版。保留上游版权和许可，预览包只供本机隔离测试。

62 张英文表合计 2,162 个键。2,081 个显示值变化，81 个保留，包括专名、编码、命令、示例、缩放值和版权声明。三处站点说明同时保留旧键及源码实际字面量作为兼容键。两张网页覆盖检索入口、网站类别、下载状态和按钮。未引入运行时依赖。

| 英文 | 采用译法 |
| --- | --- |
| Bibliography / Library | 文献库（参考文献输出场景用参考文献表） |
| Publication / Item | 文献 / 条目 |
| Cite Key / Crossref | 引用键 / 交叉引用 |
| Smart Group / Static Group / Search Group | 智能组 / 静态组 / 检索组 |
| Linked File / Orphaned File | 关联文件 / 未关联文件 |
| AutoFile / Annote / Skim Notes | 自动归档 / 注释 / Skim 批注 |

字段名、模板参数和内部键按原文保留。按钮和选项使用简短译文，详细说明放在原有工具提示中。

## 测试边界

build/BibDesk-CN-Preview.app 是官方通用二进制的独立副本，增加中文资源，在副本 Info.plist 将 SUEnableAutomaticChecks 设为 false，使用本地临时签名。签名完整性验证通过不代表开发者签名或公证。保留官方包标识，可能共用偏好、更新设置和文稿关联。不要在日常账户直接启动，不要放入 /Applications。使用隔离测试账户或虚拟机，不登录同步服务，只用合成文献和 PDF，勿在测试包中更新。隔离环境下可运行以下命令，退出后将 zh-Hans 改为 en 可测试英文。

```sh
open -n "$PWD/build/BibDesk-CN-Preview.app" --args -AppleLanguages '("zh-Hans",en)' -SUEnableAutomaticChecks NO
```

- NSBundle 逐键加载简中 2,165 项和英文 2,162 项。探针使用自己的混合本地化开关，未写入应用或用户设置。
- AppKit 直接解档原 MainMenu.nib，使用无行为的控制器替身。两种语言各枚举 167 个带标题的菜单项，逐项核对标题及快捷键字符。沙箱有 Launch Services 通知注册警告，未阻止读取。此测试不执行菜单动作。
- 181 个带标题按钮按 XIB 初始宽度、13 pt 系统字体和预留边距估算，调整 5 处后余下检索面板 Z39.50 和合并面板“全部”两项待实测。静态估算不能判定 Auto Layout 最终布局。
- 未在隔离账户启动完整应用。尚需验证原生切换和回退、窗口与动态工具栏、搜索、分组、PDF、导入导出、双向重开、Pandoc/WPS 和内存。完整源码构建需 Xcode、外部依赖和可用的检出工具。

## 维护

从工程根目录运行。使用 macOS 自带 plutil、clang 和 Python 3。禁止使用 Python 的 -O 参数，以保留断言。翻译源为 locale/zh-Hans.json，按英文显示值查找。相同英语出现不同语境时应先单独设计按表名和键覆盖的规则。locale/aliases.json 只用于三个确认的旧编码键。locale/web.json 为网页精确替换表。

```sh
mkdir -p build
python3 scripts/extract.py
python3 scripts/check.py
bash scripts/test.sh
codesign --verify --deep --strict build/BibDesk-CN-Preview.app
```

从干净副本重建时，先保留已有工作成果，使用尚不存在的输出目录。默认 python3 scripts/localize.py 生成 work/bibdesk 及 build/project.patch。bash scripts/preview.sh 使用 work/bibdesk/zh-Hans.lproj 和本机官方 6124 版创建新的预览副本，遇到已有输出会停止。不要用生成目录覆盖上游。build/project.patch 只含工程引用，需配合 zh-Hans.lproj。

升级时将 NEW 指向已完整检出的新版 bibdesk 源码根目录。比较脚本会列出英文表的新增、删除、变化、缺译和格式问题，有变化时退出码为 1。检查同键语义、网页、嵌入式文本、别名、原生语言列表、脚本与依赖后再生成新目录。生成器为当前工程结构编写，未知值会停止，防止英文误入成品。上游已加入中文时须人工合并。生成前后都应核对原始快照的 SHA256SUMS。

```sh
python3 scripts/compare.py upstream/REL_1_9_14/bibdesk "$NEW" > build/delta.json
python3 scripts/extract.py "$NEW"
python3 scripts/localize.py "$NEW" work/next
```

阶段 C 按开发计划在完整源码工作副本单独构建。此次预览不包含上游完整源码和依赖，不能替代该阶段。

## GitHub 发布目录

公开仓库保留 resources/zh-Hans.lproj、patches/project.patch、locale 和 scripts。上游快照、审计缓存及生成的 work 与 build 目录不随仓库上传。README 中列出了从官方源准备本地副本的步骤。scripts/preview.sh 优先读取重新生成的 work/bibdesk/zh-Hans.lproj，在新下载的仓库中使用 resources/zh-Hans.lproj。发布时 scripts/package.sh 从已提交的 HEAD 生成干净的源文件包及预览包。
