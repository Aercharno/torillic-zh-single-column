# Torillic（中文 / 单栏改版）

![主题预览](preview.jpg)

本仓库为 [Torillic](https://github.com/TEParsons/torillic) 主题的 Typora 中文 / 单栏改版，保留原版 D&D 5e 羊皮纸风格，针对中文写作与日常使用做了定制：单栏排版、内置中文字体、纸面随窗口伸缩，并修复界面可读性与导出问题。

## 安装

1. 打开 [Releases](https://github.com/Aercharno/torillic-zh-single-column/releases/latest)，下载最新版本的 `torillic-zh-vX.Y.Z.zip`；
2. 解压后，把 `torillic.css` 和 `torillic/` 文件夹复制到 Typora 主题目录（偏好设置 → 外观 → 打开主题文件夹）；
3. 重启 Typora，在「主题」菜单里选择 **Torillic**。

## 与原版的区别

以原版发布包（[TEParsons/typora-torillic](https://github.com/TEParsons/typora-torillic) 的 `build` 分支 / Release，样式与素材来自 [TEParsons/torillic](https://github.com/TEParsons/torillic)）为基准。配色、5e 风格引述框、表格等原版设计均保留，主要改动如下。

### 排版

| 项目 | 原版 | 本改版 |
| --- | --- | --- |
| 栏数 | 双栏 | 单栏 |
| 纸面宽度 | 固定 A4 21cm | 随窗口伸缩，上限 `--page-max`（62rem ≈ 992px） |
| 纸面内边距 | 2cm | `--page-pad`（1.5cm） |
| 正文字号 / 行距 | 12pt / 约 1.43 | `--fs-body` 18px / `--lh-body` 1.55 |
| 标题字号 | 绝对 pt（36 / 28 / 24 / 18 / 14 / 12pt） | 跟随正文的 em 倍数（2.2 / 1.8 / 1.5 / 1.3 / 1.12 / 1） |
| 代码字号 | 0.9rem | 0.92em，跟随正文字号 |
| 分页符 | 空 `h1` 强制分页、空 `h3` 强制分栏并带绿色标记 | 屏幕上取消分页 / 分栏与标记，空标题退化为普通空行（打印 / 导出 PDF 仍保留） |
| 分隔线 `hr` | 8cm 宽的左侧红条 | 居中的黄色水平分隔线 |
| 图片 | 依赖负外边距排版 | 居中显示、不超出正文宽度；长公式 / 长代码自动换行不溢出 |

除特别说明外，屏幕覆盖都限定在 `@media screen` 内，打印 / 导出 PDF 仍使用原版的 A4、12pt 与分页行为。

### 字体

- **中文字体**：内置思源宋体 Noto Serif SC，中文由思源宋体渲染，英文仍为 Alegreya（正文）/ Crimson Text（标题）。
- **代码字体**：行内代码与代码块统一为 `Source Code Pro` + 思源宋体中文回退，两者表现一致；行内代码另加浅绿纸片底与细红边，和正文一眼区分。
- **字体变量兜底**：`--head` / `--body` / `--mono` 均补上思源宋体回退，避免个别元素里的中文掉到系统默认字体。
- **代码块行号**：行号栏固定宽度并右对齐，两位数 / 三位数（到 999 行）也能正常显示，不再因 CodeMirror 测宽的字体差异折行重叠。

### 界面与内容元素

- **搜索 / 替换面板**、**右侧滚动条**：改为实色纸面底与深棕文字 / 主题黄滑块，不再透出木纹导致看不清。
- **底部按钮**（侧边栏开关、源码模式、拼写检查、字数统计）：做成米色纸片小标签常显，悬停变黄底，不铺整条底栏。
- **顶部标题栏**：改成暖纸底色 + 深棕文字，高度补齐到 28px，消除原版与正文之间的细白条。
- **菜单页**：左侧菜单与右侧内容区统一为与正文同款的米色纸面；「打开 / 导入 / 最近使用的文件」等按钮、搜索框与表格统一为纸面配色。
- **偏好设置页**：独立页面同样改为米色纸面与纸纹；左侧分类选中 / 悬停与大纲一致，输入框、下拉框、按钮、复选框与表格统一为纸面配色。
- **侧边栏（大纲 / 文件）**：整条铺满与正文同款的米色纸面与纸纹，四周加做旧焦边；大纲用树形竖线体现层级，当前标题为淡黄底 + 左侧红条、悬停淡绿，顶部有带菱形的装饰分隔线；「文件」页签的选中 / 悬停配色与大纲统一，文件列表文字改为深棕。
- **侧边栏拖动条**：悬停显示主题黄竖条，拖动参考线为亮黄色虚线（原版分别是蓝色和半透明灰虚线）。
- **YAML 头信息**：纸面绿底 + 深棕等宽字 + 红色左边线，替换原来的灰底。
- **[TOC] 目录**：淡绿纸片卡片（红色左边线、圆角、悬停变红），和正文区分开；聚焦目录时出现的工具条也改成同款配色并与卡片对齐。
- **标题内的链接**：带黄色下划线，悬停变主题紫（原版与标题文字完全一样，看不出是链接）。
- **标题层级提示**：光标悬停或点击标题时，左侧显示当前级别（h1–h6）的小标签；原版只有 h3–h6 且是淡灰色。
- **GitHub 警告框**（`[!NOTE]` 等五种）：改为带类型色底色与白字标题小标签的纸面提示卡片。
- **五、六级标题**：h5 为红色小型大写 + 左侧黄色竖线，h6 为红色小字 + 文字下方黄色虚线。
- **多级有序列表**：按层级显示 `1.` → `a.` → `i.`（四级 `A.`）。
- **嵌套引用块**：底色随层级由绿渐淡（绿 → 浅绿 → 淡绿 → 近纸白），不再三层就变纯白。
- **Mermaid 图表**：甘特图等过宽图表按纸面宽度等比缩放、不被裁切；聚焦时源码编辑区与下方图表预览同时显示。

### 导出

- **导出 HTML**：木纹背景铺满页面，大纲目录改为固定在左上角的米色纸页（与编辑器侧边栏同款纸面、树形竖线与层级配色，视口 ≤ 1320px 时自动隐藏），内容固定 21cm 居中，并修复长公式 / 长代码溢出。
- **打印 / PDF**：清零正文容器上下左右的内外边距。

跨设备用法、大纲与页边距等注意点见 [导出说明](EXPORT.md)。

## 微调

屏幕显示相关的变量集中在 `torillic.css` 的 `:root` 里：

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `--page-max` | `62rem` | 纸面最大宽度（想更宽改 68rem，想窄改 54rem） |
| `--page-pad` | `1.5cm` | 纸面内边距 |
| `--fs-body` | `18px` | 正文字号 |
| `--lh-body` | `1.55` | 行距 |
| `--mono` | `'Source Code Pro', 'Noto Serif SC', monospace` | 代码字体栈；把 `'Noto Serif SC'` 换成 `'Microsoft YaHei'` 可让代码里的中文用系统黑体 |

## 目录结构

```
.
├── torillic.css          # 主题全部样式（单文件：基础样式 + 本改版覆盖与修复）
├── preview.jpg           # 主题预览图（README 顶部），截自 examples/theme-demo.md
├── examples/
│   └── theme-demo.md     # 排版示例文档，用于预览与截图
├── torillic/
│   └── assets/           # 字体、图片等；attrib.json 记录各素材出处与授权
├── tools/
│   ├── portable_html.py  # 导出 HTML 便携化后处理脚本
│   └── portable-html.md  # 该脚本的详细用法说明
├── EXPORT.md             # 导出 HTML / PDF 与跨设备处理说明
├── LICENSE               # 沿用原版 CC0 1.0
├── CONTRIBUTING.md       # 提交信息风格参考
└── README.md
```

## 仓库与工程

- **单文件样式**：`torillic.css` 包含全部主题样式；安装时复制 `torillic.css` 与 `torillic/` 即可。
- **资源与授权**：字体、图片位于 `torillic/assets/`，出处与授权见 [`attrib.json`](torillic/assets/attrib.json)，Noto Serif SC 的 OFL 全文在 `OFL.txt`。
- **体积**：英文字体与代码字体为 WOFF2，背景图 2400×1600，预览图为 JPG。
- **本地文件**：`.gitignore` 忽略 `dist/`（本地打包的 zip）及缓存、备份文件。

## 发布新版本（维护者）

发布包就是 Typora 主题目录需要的两个条目（`torillic.css` + `torillic/`），打成一个 zip 即可：

```bash
mkdir -p dist
python - <<'EOF'
import zipfile, os
out = "dist/torillic-zh-vX.Y.Z.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write("torillic.css")
    for root, dirs, files in os.walk("torillic"):
        for f in files:
            p = os.path.join(root, f)
            z.write(p, p)
print(out)
EOF
```

然后到 GitHub 仓库的 **Releases → Draft a new release**：选择或新建 tag（如 `v1.0.1`）→ 标题同 tag → 把 zip 拖进附件区 → **Publish release**。用户从 Releases 下载解压即可安装。

## 许可

沿用原版 [CC0 1.0](LICENSE)。原主题作者 [Todd Parsons (TEParsons)](https://github.com/TEParsons)，原始样式仓库：[TEParsons/torillic](https://github.com/TEParsons/torillic)，原 Typora 封装仓库：[TEParsons/typora-torillic](https://github.com/TEParsons/typora-torillic)。本仓库为独立仓库（非 GitHub fork），与原仓库没有同步提交历史。

本仓库新增的 Noto Serif SC 字体遵循 [SIL Open Font License 1.1](torillic/assets/fonts/NotoSerifSC/OFL.txt)，版权归 Adobe 与 Google 所有；其余素材的出处与授权见 [`torillic/assets/attrib.json`](torillic/assets/attrib.json)。
