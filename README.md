# BibDesk 文献管理器（简体中文版）

**BibDesk-CN** 为 macOS 上的 [BibDesk](https://bibdesk.sourceforge.io/) 提供简体中文界面。你可以用中文管理 BibTeX 文献库、查找文献、整理分组、关联 PDF 和生成引用键。保留英文界面及原有文件格式，无需额外后台服务。

[下载中文预览版与语言包](https://github.com/MrLiu789/BibDesk-CN/releases) · [原版下载](https://sourceforge.net/projects/bibdesk/files/BibDesk/BibDesk-1.9.14/) · [反馈问题](https://github.com/MrLiu789/BibDesk-CN/issues)

> 本项目是独立维护的非官方本地化项目。基于 BibDesk 1.9.14（6124），支持 Apple Silicon 和 Intel 的通用二进制。当前为预览版，未完成完整应用启动、文献导入导出及内存对比测试。

## 选择下载内容

| 文件 | 用途 |
| --- | --- |
| `BibDesk-CN-1.9.14-preview.1-macOS-universal.zip` | 已加入中文资源的应用副本，仅供隔离测试 |
| `BibDesk-CN-1.9.14-preview.1-resources.zip` | 简体中文语言包、工程补丁、翻译源与维护脚本 |
| `SHA256SUMS` | 下载到同一文件夹后，运行 `shasum -a 256 -c SHA256SUMS` 校验两个 ZIP |

### 试用前请阅读

1. 预览应用由官方二进制副本添加资源并重新临时签名生成，未使用开发者证书签名或公证。macOS 可能阻止启动。也可以使用下方脚本在本机制作副本。
2. 使用独立测试账户或虚拟机和样例文献库。解压后保留独立目录，不覆盖原版。预览版和原版包标识相同，可能共用偏好设置及文件关联。不要使用真实文献库，不要在预览版内更新。
3. 预览版跟随系统语言。也可在解压后的应用所在目录运行下列命令。切换到英文时先退出应用，再把语言参数改为 `'(en)'`。

```sh
open -n ./BibDesk-CN-Preview.app --args -AppleLanguages '("zh-Hans",en)' -SUEnableAutomaticChecks NO
```

## 汉化范围与验证

覆盖主菜单、文献编辑、设置、工具栏、分组、搜索、导入导出提示和内嵌网页。62 张字符串表共 2,162 个原键，其中 2,081 个显示值已翻译，81 个专名、格式示例等保留原文。另有 3 个编码兼容键。帮助书、第三方组件和原版致谢保留原文。

已核对中英文资源加载、占位符、工程引用和 167 个静态菜单项的标题与快捷键字符。按钮宽度为静态估算，仍需在真实窗口复核。详细记录见[汉化与维护](docs/阶段B-汉化与维护.md)。

## 本地制作预览副本

需要 macOS、Python 3、Command Line Tools 和位于 `/Applications/BibDesk.app` 的官方 1.9.14（6124）。在本仓库根目录运行以下命令。脚本只写入新建的 build 目录，不覆盖已有预览应用。

```sh
bash scripts/preview.sh
```

如需重新生成翻译及检查界面，请先将[官方源码](https://svn.code.sf.net/p/bibdesk/svn/tags/REL_1_9_14/bibdesk/)导出至 `upstream/REL_1_9_14/bibdesk`。以下步骤使用 Subversion，省略编译所需的外部依赖，仅用于处理资源。

```sh
mkdir -p upstream/REL_1_9_14
svn export --ignore-externals -r 30906 https://svn.code.sf.net/p/bibdesk/svn/tags/REL_1_9_14/bibdesk@30906 upstream/REL_1_9_14/bibdesk
python3 scripts/localize.py
bash scripts/test.sh
```

## 原项目与致谢

感谢 [BibDesk 开发团队](https://sourceforge.net/projects/bibdesk/)，包括 Christiaan M. Hofman、Adam R. Maxwell、Michael O. McCracken 及其他贡献者。本仓库仅维护中文本地化改动。原版版权归 Michael O. McCracken 及相关权利人所有。

[官方源码仓库](https://sourceforge.net/p/bibdesk/svn/) · [官方汉化指南](https://sourceforge.net/p/bibdesk/wiki/BibDesk_Localization/) · [版权与来源](NOTICE.md) · [原版 BSD 及 Omni 许可全文](BibDesk-CREDITS.txt)
