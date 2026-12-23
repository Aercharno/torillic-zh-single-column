# 导出 HTML 手动内嵌工具

`portable_html.py` 用来把 Typora 导出的 HTML 处理成单个自包含文件，解决两个问题：

1. Typora 导出 HTML 时，主题里的背景、纸纹会被写成本机绝对路径（`file:///C:/Users/<用户名>/...`），拷到其他设备后无法显示；正文里插入的本地图片则仍是相对路径，单独拷走 HTML 也会丢图；
2. 主题字体的 `@font-face` 不会写进导出文件，浏览器会退回系统默认字体。

脚本会把上述图片资源、13 个主题字体（Alegreya / Crimson Text / Source Code Pro / Noto Serif SC）以及**正文里插入的本地图片**（相对路径、本地绝对路径或 `file:///` 形式，如 `![](img/图片.png)`）全部转成 data URI 内嵌进 HTML。输出 `<原名>_全内嵌.html`，拷到任何设备都能完整显示。

> 正文图片按导出 HTML 所在目录解析相对路径；找不到原图时会列出缺失图片并提示「把 HTML 放到图片所在目录（通常是 Markdown 源文件所在目录）后重跑」，远程 `http(s)://` 图片和已是 `data:` 的图片不处理。

## 运行要求

- Python 3（只用标准库，无需安装第三方依赖）；
- 脚本需留在本仓库内，旁边有 `torillic/assets/`（内含字体与图片）。脚本会从自身位置向上查找 `torillic/assets`，也能从当前工作目录向上查找，因此放在 `tools/`、仓库根目录或任意子目录都能运行；若把脚本单独拷到仓库外，需用 `--assets` 指定 `torillic/assets` 的位置。

## 用法

在仓库根目录或任意目录执行：

```bash
# 默认：生成 <原名>_全内嵌.html（图片 + 字体全部内嵌）
python tools/portable_html.py "D:\path\导出文件.html"

# 指定输出路径（可选）
python tools/portable_html.py "D:\path\导出文件.html" --out "D:\path\out.html"

# 指定主题 assets 目录（可选，默认自动查找）
python tools/portable_html.py "D:\path\导出文件.html" --assets "D:\path\torillic\assets"
```

也可以直接双击 `tools/portable_html.py`：窗口会提示把导出的 HTML 拖进去，回车后开始处理，结束后停在「按回车键退出…」。

运行成功会打印类似输出：

```
输出: D:\path\导出文件_全内嵌.html  (5.80 MiB)
图片替换: 主题资源 9 处 + 正文图片 2 处；移除本机 @import: 1 处；注入字体: 13 个
```

## 说明

- 内嵌后文件会明显变大，这是图片和 2.2MB 字体以 base64 写入 HTML 的体积成本；
- 处理后大纲栏功能正常，跳转与标题展开 / 折叠都可用（SingleFile 保存的版本会失去展开 / 折叠）；
- 内嵌只解决资源与字体跨设备一致的问题，页面仍按桌面纸宽（21cm）排版；手机竖屏（宽度小于 794px）会左右裁切；
- 每次重新从 Typora 导出 HTML 后，都需要重新跑一遍脚本。
