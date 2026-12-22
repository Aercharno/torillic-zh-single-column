#!/usr/bin/env python3
"""把 Typora 导出的 HTML 处理成可跨设备使用的便携版。

背景：Typora 导出 HTML 时会
  1. 把主题里的图片 / 背景写成 `file:///C:/Users/<你>/AppData/.../themes/torillic/...` 本机绝对路径，
     拷到别的设备就打不开（木纹背景消失、纸纹失效）；
  2. 不导出主题的 `@font-face`，只留下 CSS 字体名，任何设备上都会退回系统默认字体。

本脚本读取导出的 HTML 和仓库里的 `torillic/assets`，把上述本机绝对路径替换为 data URI，
并注入 13 个主题字体的 `@font-face`（woff2 也以 data URI 内嵌）；同时把正文里插入的本地图片
（相对路径、绝对路径或 file:/// 形式）也内嵌为 data URI，输出单个自包含 HTML。

用法（在仓库根目录或任意目录）：
  python tools/portable_html.py "D:\\path\\to\\导出的文件.html"
  python tools/portable_html.py "D:\\path\\to\\导出的文件.html" --out "D:\\path\\全内嵌.html"

输出 `<原名>_全内嵌.html`：图片 + 字体全部内嵌，拷到任何设备都能直接打开。
"""
from __future__ import annotations

import argparse
import base64
import html as html_mod
import mimetypes
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# 主题字体：family, weight, style, 相对 assets/fonts 的路径
FONT_FACES = [
    ("Alegreya", 400, "normal", "Alegreya/Alegreya-Regular.woff2"),
    ("Alegreya", 400, "italic", "Alegreya/Alegreya-Italic.woff2"),
    ("Alegreya", 700, "normal", "Alegreya/Alegreya-Bold.woff2"),
    ("Alegreya", 700, "italic", "Alegreya/Alegreya-BoldItalic.woff2"),
    ("Crimson Text", 400, "normal", "CrimsonText/CrimsonText-Regular.woff2"),
    ("Crimson Text", 400, "italic", "CrimsonText/CrimsonText-Italic.woff2"),
    ("Crimson Text", 700, "normal", "CrimsonText/CrimsonText-Bold.woff2"),
    ("Crimson Text", 700, "italic", "CrimsonText/CrimsonText-BoldItalic.woff2"),
    ("Source Code Pro", 400, "normal", "SourceCodePro/SourceCodePro-Regular.woff2"),
    ("Source Code Pro", 400, "italic", "SourceCodePro/SourceCodePro-Italic.woff2"),
    ("Source Code Pro", 700, "normal", "SourceCodePro/SourceCodePro-Bold.woff2"),
    ("Source Code Pro", 700, "italic", "SourceCodePro/SourceCodePro-BoldItalic.woff2"),
    ("Noto Serif SC", 500, "normal",
     "NotoSerifSC/noto-serif-sc-chinese-simplified-500-normal.woff2"),
]

FILE_URL_RE = re.compile(r"file:///[^\"')\s]+")
IMPORT_RE = re.compile(r"@import\s+url\(\s*[\"']?file:///[^)]*?[\"']?\s*\)\s*;?")
# 正文里的图片标签：<img ... src="...">（保留前面属性与引号，只替换 src 值）
IMG_SRC_RE = re.compile(r'(<img\b[^>]*?\bsrc\s*=\s*)(["\'])(.*?)\2', re.I | re.S)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0]
    if path.suffix.lower() == ".woff2":
        mime = "font/woff2"
    mime = mime or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def font_css(assets: Path) -> str:
    css = "\n/* embedded theme fonts */\n"
    for family, weight, style, rel in FONT_FACES:
        p = assets / "fonts" / rel
        if not p.exists():
            print(f"  [warn] 缺少字体文件，跳过: {p}")
            continue
        css += (
            "@font-face {\n"
            f'  font-family: "{family}";\n'
            f'  src: url("{data_uri(p)}") format("woff2");\n'
            f"  font-weight: {weight};\n"
            f"  font-style: {style};\n"
            "}\n"
        )
    return f'<style id="embedded-fonts">{css}</style>\n'


def resolve_local_image(raw: str, html_dir: Path) -> Path | None:
    """把 <img src> 的值解析成磁盘上的本地文件路径；不是本地图片或找不到则返回 None。"""
    s = html_mod.unescape(raw.strip())
    if not s or s.startswith(("data:", "http://", "https://", "//", "blob:", "#")):
        return None
    s = s.split("#", 1)[0].split("?", 1)[0]
    if s.lower().startswith("file:///"):
        s = unquote(s[8:])
        s = re.sub(r"^/([A-Za-z]:)", r"\1", s)       # file:///C:/... -> C:/...
    else:
        s = unquote(s)
        if not (re.match(r"^[A-Za-z]:[\\/]", s) or s.startswith("\\\\") or s.startswith("/")):
            s = str((html_dir / s).resolve())
    p = Path(s)
    return p if p.is_file() else None


def find_assets() -> Path | None:
    """从脚本所在目录向上逐级查找 torillic/assets，找不到再从当前工作目录向上找。"""
    starts = [Path(__file__).resolve().parent, Path.cwd().resolve()]
    for start in starts:
        for base in (start, *start.parents):
            cand = base / "torillic" / "assets"
            if (cand / "fonts").is_dir():
                return cand
    return None


def build_index(assets: Path) -> dict[str, Path]:
    """文件名 -> 资产路径（主题里的图片名都唯一：torillic-bg.jpg / paper-texture.png ...）"""
    idx: dict[str, Path] = {}
    for p in assets.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"):
            idx.setdefault(p.name, p)
    return idx


def main() -> int:
    # 无参数（例如在资源管理器里双击脚本）：进入交互模式，提示拖入/粘贴 HTML 路径，结束后暂停等待回车，窗口不会一闪而过
    interactive = len(sys.argv) == 1
    if interactive:
        print("Typora 导出 HTML 便携化工具")
        try:
            path = input("请把导出的 HTML 文件拖到这里再按回车（直接回车退出）：").strip().strip('"').strip("'")
        except EOFError:
            return 1
        if not path:
            return 1
        sys.argv.append(path)

    def finish(code: int) -> int:
        if interactive:
            try:
                input("\n按回车键退出…")
            except EOFError:
                pass
        return code

    ap = argparse.ArgumentParser(description="把 Typora 导出的 HTML 处理成可跨设备使用的单文件（图片与字体全内嵌）")
    ap.add_argument("input", help="Typora 导出的 HTML 文件")
    ap.add_argument("--out", help="输出路径（默认：<原名>_全内嵌.html）")
    ap.add_argument("--assets", help="主题 assets 目录（默认：自动向上查找仓库里的 torillic/assets）")
    args = ap.parse_args()

    src = Path(args.input).expanduser().resolve()
    if not src.is_file():
        print(f"找不到输入文件: {src}")
        return finish(1)
    if args.assets:
        assets = Path(args.assets).expanduser().resolve()
    else:
        assets = find_assets() or (Path(__file__).resolve().parent.parent / "torillic" / "assets")
    if not (assets / "fonts").is_dir():
        print(f"找不到主题 assets 目录: {assets}\n请用 --assets 指定 torillic/assets 的位置")
        return finish(1)

    html = src.read_text(encoding="utf-8", errors="replace")
    index = build_index(assets)
    warn_missing: set[str] = set()

    # 1) 去掉指向 themes 根目录的无效 @import
    html, n_import = IMPORT_RE.subn("/* removed invalid local @import */", html)

    # 2) 图片 / 背景：本机绝对 file:/// 路径 -> data URI
    out_html = Path(args.out).expanduser().resolve() if args.out else src.with_name(src.stem + "_全内嵌.html")

    def repl(match: re.Match[str]) -> str:
        url = match.group(0)
        name = unquote(url.rstrip("/").split("/")[-1])
        path = index.get(name)
        if path is None:
            warn_missing.add(name or url)
            return url
        return data_uri(path)

    html, n_img = FILE_URL_RE.subn(repl, html)

    # 2b) 正文里的本地图片（相对路径 / 本地绝对路径 / file:///）：同样内嵌为 data URI
    n_doc_img = 0
    missing_imgs: list[str] = []

    def repl_img(m: re.Match[str]) -> str:
        nonlocal n_doc_img
        raw = m.group(3)
        path = resolve_local_image(raw, src.parent)
        if path is None or path.suffix.lower() not in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp", ".ico", ".avif"):
            if not raw.strip().lower().startswith(("data:", "http://", "https://", "//", "blob:", "#")):
                missing_imgs.append(raw)
            return m.group(0)
        n_doc_img += 1
        return f"{m.group(1)}{m.group(2)}{data_uri(path)}{m.group(2)}"

    html = IMG_SRC_RE.sub(repl_img, html)

    # 3) 字体：注入 @font-face（woff2 -> data URI）
    n_fonts = 0
    if 'id="embedded-fonts"' not in html:
        n_fonts = sum(1 for _, _, _, rel in FONT_FACES if (assets / "fonts" / rel).exists())
        html = html.replace("</head>", font_css(assets) + "</head>", 1)
    else:
        print("  [info] HTML 中已存在 embedded-fonts，跳过字体注入")

    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html, encoding="utf-8")

    # 4) 报告
    left = FILE_URL_RE.findall(html)
    size = out_html.stat().st_size
    print(f"输出: {out_html}  ({size / 1048576:.2f} MiB)")
    print(f"图片替换: 主题资源 {n_img} 处 + 正文图片 {n_doc_img} 处；移除本机 @import: {n_import} 处；注入字体: {n_fonts} 个")
    if left:
        print(f"  [warn] 仍有 {len(left)} 处 file:/// 引用未处理（可能是主题之外的本地文件）:")
        for u in left[:5]:
            print("    ", u)
    if warn_missing:
        print(f"  [warn] 以下引用的主题资源在 assets 里找不到，保持原样: {sorted(warn_missing)}")
    if missing_imgs:
        print(f"  [warn] 以下正文图片找不到对应文件（按导出 HTML 所在目录解析），保持原样:")
        for u in sorted(set(missing_imgs))[:10]:
            print("    ", u)
        print("  [提示] 请把导出的 HTML 放到图片所在的目录（通常是 Markdown 源文件所在目录），")
        print("         再重新运行本脚本即可内嵌正文图片；也可把图片文件夹一起拷到 HTML 旁边。")
    return finish(0)


if __name__ == "__main__":
    sys.exit(main())
