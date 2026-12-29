# BibDesk-CN 阶段 A 源码审计

## 基线和范围

本机为 macOS 26.5.2（25F84）、arm64。只读检查 /Applications/BibDesk.app，版本 1.9.14（6124），主程序含 arm64 与 x86_64，包标识 edu.ucsd.cs.mmccrack.bibdesk，入口 MainMenu，开发语言 en。未启动应用或读取用户文献库。

[官网](https://bibdesk.sourceforge.io/)与[官方更新源](https://bibdesk.sourceforge.io/bibdesk.xml)均指向 1.9.14。用户提供的 /p/bibdesk/code/ 跳转项目主页，实际使用[官方 SVN](https://sourceforge.net/p/bibdesk/svn/) 的 [REL_1_9_14 快照](https://svn.code.sf.net/p/bibdesk/svn/!svn/bc/30906/tags/REL_1_9_14/bibdesk/)。30906 是读取快照的仓库修订号。Configurations/BibDesk-Common.xcconfig 的 MARKETING_VERSION 和 CURRENT_PROJECT_VERSION 与本机一致。标签目录另有 RL_1_9_15，未见官网和更新源将它列为当前稳定版。

项目内 upstream/REL_1_9_14/bibdesk 保存 952 个原始审计文件，含主目录 338 个 .m、341 个 .h、界面、三语资源、工程配置和构建脚本。未完整检出帮助、图片、子工程、外部依赖等，不能直接构建。保留文件头和 Credits.rtf。BibDocument.m 文件头含三条款 BSD 授权条件，分发前须另核各组件许可、版权声明、免责条款，不能以单文件推断全包。

## 汉化清单

[官方汉化指南](https://sourceforge.net/p/bibdesk/wiki/BibDesk_Localization/)提到旧式 English.lproj 和本地化 XIB。当前 Bibdesk.xcodeproj/project.pbxproj 的 knownRegions 为 en、fr、de、Base。54 个 Base.lproj/*.xib 均启用 Auto Layout，安装后对应 54 个 .nib。每种语言有 62 张 .strings、2 个 RTF 和 2 个 HTML。英文表共 2,162 个表内键，逐表解析后键值与本机英文全部相同。计数包含重复文案、符号、专名及无需翻译的值。

| 优先级 | 范围 | 规模与处理 |
| --- | --- | --- |
| 第一批 | MainMenu、BibDocument、DocumentMainTable、BDSKEditor | 192、62、1、24 键。核查菜单、主表、侧栏和编辑器，保留快捷键、对象 ID、绑定 |
| 第一批 | Localizable | 906 键，覆盖工具栏、操作、提示、错误和导入导出。BibDocument_Toolbar.m:99–101 分别设置短标签、定制面板标签和提示 |
| 第一批 | 设置 | 12 张 BibPref_* 共 344 键，另有 BDSKPreferences 2 键、独立 Preferences 100 键。核对偏好项标题与搜索 |
| 第二批 | 其他 37 张界面表 | 390 键。含搜索组、合并、查找、文件关联、打开和保存附件视图、文本导入、预览与错误面板 |
| 第二批 | 其余独立表 | BibTeXKeys 15、InfoPlist 15、ScriptHooks 13、ServicesMenu 8、TemplateOptions 72、ZoomValues 18。只处理显示值，保留服务路径结构、字段键和数字格式 |
| 单独检查 | 根目录 6 个 XIB | BDSKCustomCiteDrawer、BDSKWebGroupView、ComplexStringEditor、DocumentGroupView、DocumentPreview、FieldSheet。常见标题及占位属性只发现 URL 和 Text Cell，须运行检查动态赋值 |
| 内容边界 | WebGroupStartPage.html、WebGroupDownloads.html、ReadMe.rtf、Credits.rtf | 核查内嵌网页可见文本和链接。保留版权与署名，帮助书、第三方框架另列范围 |

54 张界面表共 1,015 键，8 张独立表共 1,147 键。界面键的对象 ID 均能在对应 XIB 中找到。此检查不证明属性有效或运行时无截断。

## 静态检查发现

- 主目录逐行匹配 NSLocalizedString，跳过整行 // 注释，得到 1,394 处候选，1,391 处命中英文表。不是编译器分析，不能据此推断所有运行路径。BDSKGoogleScholarParser.m:61、BDSKNumdamParser.m:154、BDSKProjectEuclidParser.m:142 含八进制转义，按 UTF-8 解码后与表内乱码键不同。保留原键，先验证运行时查找，再决定是否补兼容键。
- 德法表相对于英文均缺 Copy Page Location To Linked URL，见 BDSKTextImportController.m:1211。以英语为底表。BDSKPersistentSearch.m:127–128 的英文弹窗限 DEBUG，避免误算为正式版漏译。
- 113 个英文值初筛含 printf 风格格式参数。后续逐键检查类型、个数、顺序或位置索引、转义百分号、换行、前后空格和拼接片段。当前统计不代替格式校验。
- BDSKMainTableView.m 与 BDSKMergeController.m 动态查 BibTeXKeys。BDSKCondition.m:110–112 记录智能分组持久化键的兼容历史。保留 AllFields、Bdsk-File、Bdsk-Url、引用键及模板标记；核查跨语言重开和导出。

## 最小变更方案

在独立工作副本新增 zh-Hans.lproj，向 knownRegions 和已有 PBXVariantGroup 添加中文引用，沿用 Base XIB 和主程序。以完整英文键值生成中文表后覆盖已译值，另记翻译状态，避免缺键直接显示内部标识。保留原英文资源，使用 macOS 应用语言选择，隔离测试中验证简中、英文及缺译回退。先用简短译文处理窄按钮、分栏、工具栏和组合提示，逐屏测试最小窗口和默认窗口。确需改约束时单列差异并复测原语言。不加运行时依赖。

## 构建与验证风险

1. [开发指南](https://sourceforge.net/p/bibdesk/wiki/Developer_Information/)及[构建入口](https://sourceforge.net/p/bibdesk/wiki/BuildingFromSVN/)对应 Bibdesk.xcodeproj，主目标 BibDesk，配置 ARCHS_STANDARD、macOS 10.13，Quick Look 子目标另有最低系统要求。本机活动目录 /Library/Developer/CommandLineTools，xcodebuild -version 失败，xcrun --find ibtool 失败，未发现 svn 命令。需完整 Xcode 和可用的源码检出工具。未安装依赖或改动系统设置。
2. SVN externals 实测见 audit/externals.xml。vendorsrc、QuickLook-BibDesk 指向同级目录，SkimNotes 指向另一仓库 trunk，须单独固定兼容修订。安装包有 AGRegex、BTParse、FileView、SkimNotesBase、Sparkle、yaz 六个框架，构建时还需核对导入器、Quick Look、帮助生成和签名。
3. 主目标构建阶段含 Genstrings、Ibtool、Resources、Build Help、Copy Help。Release 会重写英文表，使用独立工作副本和构建前后差异检查。build_bibdesk.py 假设 /usr/bin/svn 并执行更新，不直接运行发布脚本。后续用 xcodebuild 指定项目、目标、arm64 和独立输出目录。
4. 同包标识可能共用偏好、自动更新和文档关联。隔离账户或虚拟机内验证，关闭测试环境自动更新，不替换原版。按开发计划实测启动、内存、文献往返、PDF、搜索和分组，另查 Pandoc 引用键及 WPS 粘贴。当前无构建、运行、布局或性能验收结论。

## 复核

在项目根目录运行 shasum -a 256 -c audit/SHA256SUMS 核对原件。audit/fetch.py 配合已保存的 SVN 目录索引补取审计文件。python3 audit/inventory.py 使用 macOS plutil 和本机应用重建 audit/resources.csv、audit/calls.csv 及校验清单，重建前先验证旧清单。该脚本用于本次基线审计，跨版本维护脚本列入阶段 D。
