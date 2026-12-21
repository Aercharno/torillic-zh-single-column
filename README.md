# Torillic（中文 / 单栏改版）

![主题预览](preview.jpg)

基于 [TEParsons/typora-torillic](https://github.com/TEParsons/typora-torillic) 的 Typora 主题，保留原版 D&D 5e 羊皮纸风格，针对中文写作与日常使用做了定制：单栏排版、内置中文字体、纸面随窗口伸缩，并修复界面可读性与导出问题。

## 安装

1. 打开 [Releases](https://github.com/Aercharno/typora-torillic-zh-single-column/releases/latest)，下载最新版本的 `torillic-zh-vX.Y.Z.zip`；
2. 解压后，把其中的 `torillic.css`、`torillic.user.css` 和 `torillic/` 文件夹复制到 Typora 主题目录（偏好设置 → 外观 → 打开主题文件夹）；
3. 重启 Typora，在「主题」菜单里选择 **Torillic**。

> 也可以 `git clone` 本仓库，然后把根目录的 `torillic.css`、`torillic.user.css`、`torillic/` 复制进主题目录。

## 与原版的区别

以原版发布包（[TEParsons/typora-torillic](https://github.com/TEParsons/typora-torillic) 的 `build` 分支 / Release）为基准。配色、5e 风格引述框、表格、钱币图标等原版设计均保留，主要改动如下。

### 排版

| 项目 | 原版 | 本改版 |
| --- | --- | --- |
| 栏数 | 双栏 | 单栏 |
| 纸面宽度 | 固定 A4 21cm | 随窗口伸缩，上限 `--page-max`（62rem ≈ 992px） |
| 纸面内边距 | 2cm | `--page-pad`（1.5cm） |
| 正文字号 / 行距 | 12pt / 约 1.43 | `--fs-body` 18px / `--lh-body` 1.55 |
| 标题字号 | 绝对 pt（36 / 28 / 24 / 18 / 14 / 12pt） | 跟随正文的 em 倍数（2.2 / 1.8 / 1.5 / 1.3 / 1.12 / 1） |
| 代码字号 | 0.9rem | 0.92em，跟随正文字号 |
| 分页符 | 空 `h1` 强制分页、空 `h3` 绿色分页标记 | 屏幕上取消，退化为普通间距（打印 / 导出 PDF 仍保留） |
| 分隔线 `hr` | 8cm 宽的左侧红条 | 居中的黄色水平分隔线 |
| 图片 | 依赖负外边距排版 | 居中显示、不超出正文宽度；长公式 / 长代码自动换行不溢出 |

除特别说明外，屏幕覆盖都限定在 `@media screen` 内，打印 / 导出 PDF 仍使用原版的 A4、12pt 与分页行为。

### 字体

- **中文字体**：内置思源宋体 Noto Serif SC，中文由思源宋体渲染，英文仍为 Alegreya（正文）/ Crimson Text（标题）。
- **代码字体**：行内代码与代码块统一为 `Source Code Pro` + 思源宋体中文回退，两者表现一致；行内代码另加浅绿纸片底与细红边，和正文一眼区分。
- **字体变量兜底**：`--head` / `--body` / `--mono` 均补上思源宋体回退，避免个别元素里的中文掉到系统默认字体。

### 界面与内容元素

- **搜索 / 替换面板**、**右侧滚动条**：改为实色纸面底与深棕文字 / 主题黄滑块，不再透出木纹导致看不清。
- **底部按钮**（侧边栏开关、源码模式、拼写检查、字数统计）：做成米色纸片小标签常显，悬停变黄底，不铺整条底栏。
- **YAML 头信息**：纸面绿底 + 深棕等宽字 + 红色左边线，替换原来的灰底。
- **[TOC] 目录**：淡绿纸片卡片（红色左边线、圆角、悬停变红），和正文区分开。
- **标题层级提示**：光标悬停或点击标题时，左侧显示当前级别（h1–h6）的小标签；原版只有 h3–h6 且是淡灰色。
- **GitHub 警告框**（`[!NOTE]` 等五种）：改为带类型色底色与白字标题小标签的纸面提示卡片。
- **五、六级标题**：h5 为红色小型大写 + 左侧黄色竖线，h6 为红色小字 + 文字下方黄色虚线。
- **多级有序列表**：按层级显示 `1.` → `a.` → `i.`（四级 `A.`）。
- **嵌套引用块**：底色随层级由绿渐淡（绿 → 浅绿 → 淡绿 → 近纸白），不再三层就变纯白。
- **Mermaid 甘特图**：固定在纸面宽度内，侧边栏收起时不再被裁切。

### 导出

- **导出 HTML**：木纹背景铺满页面、侧边栏透明化、内容固定 21cm 居中，并修复长公式 / 长代码溢出。
- **打印 / PDF**：清零正文容器的页边距；PDF 上下白边的说明见下文。

### 仓库与工程

- 采用发布包布局：根目录 `torillic.css` + `torillic.user.css` + `torillic/`，clone 后可直接复制到主题目录（原版 `main` 只是 CI 打包仓库）。
- 移除原版 CI 与占位文件 `torillic.stub`，删除遗留的 `torillic/torillic.user.css`。
- 新增排版示例 [`examples/theme-demo.md`](examples/theme-demo.md) 与预览图 `preview.jpg`。
- `attrib.json` 补充 Noto Serif SC 的出处与 SIL OFL 1.1 授权，并附 `OFL.txt`。
- 精简体积：12 个 TTF 字体转为 WOFF2（约 1.9MB → 0.7MB）；背景图由 6000×4000 压缩为 2400×1600；预览图用 JPG。
- 重写 README 与 `CONTRIBUTING.md`；`.gitignore` 增加 `.backup/`、`*.bak*`、`dist/`。

## 目录结构

```
.
├── torillic.css          # 主题入口（Typora 主题列表里选的 torillic），@import 主题本体
├── torillic.user.css     # 用户级自定义 CSS（中文 / 单栏 / 字号 / 界面与元素修复等覆盖）
├── preview.jpg           # 主题预览图（README 顶部），截自 examples/theme-demo.md
├── examples/
│   └── theme-demo.md     # 排版示例文档，用于预览与截图
├── torillic/
│   ├── torillic.css      # 主题本体（原版 + 导出/打印相关增补）
│   └── assets/           # 字体、图片、钱币图标等；attrib.json 记录各素材出处与授权
├── LICENSE               # 沿用上游 CC0 1.0
├── CONTRIBUTING.md       # 提交信息风格参考
└── README.md
```

## 微调

屏幕显示相关的变量集中在 `torillic.user.css` 的 `:root` 里：

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `--page-max` | `62rem` | 纸面最大宽度（想更宽改 68rem，想窄改 54rem） |
| `--page-pad` | `1.5cm` | 纸面内边距 |
| `--fs-body` | `18px` | 正文字号 |
| `--lh-body` | `1.55` | 行距 |
| `--mono` | `'Source Code Pro', 'Noto Serif SC', monospace` | 代码字体栈；把 `'Noto Serif SC'` 换成 `'Microsoft YaHei'` 可让代码里的中文用系统黑体 |

## 导出 PDF 说明

**导出 PDF 时页面上下会有白边，这是 Typora 内置导出器的固定行为，无法通过主题 CSS 去掉。**

原因是 Typora 导出 PDF 时，会在每一页的正文之上再叠加两块纯白的页眉 / 页脚遮罩（各高 46.08pt ≈ 16.26mm），即使「页首」「页尾」都设为「无」也照样绘制。它们是在正文之后画上去的，主题和 `user.css` 都覆盖不了。

所以导出设置请按下面来：

| 页边距设置 | 结果 |
| --- | --- |
| 默认（上下 16mm） | 字完整，上下留约 16mm 白边（正常现象） |
| 自定义：上 / 下 ≥ 17mm | 字完整，上下留约 16.3mm 白边；左 / 右可填 0，不挡字 |
| 自定义：上 / 下 < 16.3mm（如 0mm） | 正文铺满整页后被白色遮罩盖住，**上下文字会被截断** |

想要不同观感可以走 HTML 路线，各有取舍：

- **推荐：导出 HTML**。网页效果比 PDF 好看，侧边栏目录可以点击跳转。但导出的 HTML 依赖同目录的 `torillic/` 资源，文件里有图片时拷到其他设备会显示不出来。解决办法：在 Chrome / Edge 装 **SingleFile** 扩展，本地打开导出的 HTML 后用扩展「保存网页」，得到的单个 HTML 会把图片等资源全部内嵌，换设备也能正常打开。
- **注意展开标题**：SingleFile 保存后，侧边栏目录的跳转仍正常，但大标题的展开 / 折叠会失效，所以导出 HTML 前，先在 Typora 左侧大纲里把所有标题全部展开后再导出。
- **HTML → 浏览器打印为 PDF**：把上面的 HTML 用浏览器打开后打印、另存为 PDF（边距选「无」并勾选「背景图形」）。效果能看，但不如直接看 HTML 美观；和 Typora 直接导出 PDF 相比，区别只是**页与页之间没有白边**，最后一页内容结束后剩下的纸面仍然是白色。
- **Typora 直接导出 PDF**：页与页之间有白边，最后一页纸面背景结束后的剩余区域也是白色；另外若把上下边距改到 16.3mm 以下，还会出现上面说的文字被遮罩截断。

## 发布新版本（维护者）

发布包就是 Typora 主题目录需要的三个条目，打成一个 zip 即可：

```bash
mkdir -p dist
python - <<'EOF'
import zipfile, os
out = "dist/torillic-zh-vX.Y.Z.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.write("torillic.css"); z.write("torillic.user.css")
    for root, dirs, files in os.walk("torillic"):
        for f in files:
            p = os.path.join(root, f)
            z.write(p, p)
print(out)
EOF
```

然后到 GitHub 仓库的 **Releases → Draft a new release**：选择或新建 tag（如 `v1.0.1`）→ 标题同 tag → 把 zip 拖进附件区 → **Publish release**。用户从 Releases 下载解压即可安装。

## 许可

沿用上游 [CC0 1.0](LICENSE)。原始主题作者 [Todd Parsons (TEParsons)](https://github.com/TEParsons)，原始仓库：[TEParsons/typora-torillic](https://github.com/TEParsons/typora-torillic)。

本仓库新增的 Noto Serif SC 字体遵循 [SIL Open Font License 1.1](torillic/assets/fonts/NotoSerifSC/OFL.txt)，版权归 Adobe 与 Google 所有；其余素材的出处与授权见 [`torillic/assets/attrib.json`](torillic/assets/attrib.json)。
