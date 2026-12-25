#!/usr/bin/env python3
"""
Step 1: 将 11 个排印样张/字体样例章的视觉样张页精准裁切为高清白底 WebP 插图，
        剥离误抽的德文/拉丁文样张文本，仅保留原书底部的中文解说词。
Step 2: 为全书所有含插图的章节自动套用「左文右图」（.book-spread）双栏对照排版，
        纯文字章节保持原有黄金比例单栏排版不变。
"""
import json
import re
import subprocess
import sys
from pathlib import Path
import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 模板 A：上半部分（y=245..695）为视觉排印样张，下半部分（y>=700）为中文解说词
TEMPLATE_A_PAGES = {
    "07-typographic-measuring-system": [
        (18, "图：西塞罗与厘米度量标尺及 6 点至 60 点 Helvetica 字号阶梯（p.18）"),
    ],
    "08-typeface-alphabets": [
        (21, "图：Garamond（加拉蒙体）字母表与数字字样（p.21）"),
        (22, "图：Caslon（卡斯隆体）字母表与数字字样（p.22）"),
        (23, "图：Baskerville（巴斯克维尔体）字母表与数字字样（p.23）"),
        (24, "图：Bodoni（博多尼体）字母表与数字字样（p.24）"),
        (25, "图：Clarendon（卡拉伦登体）字母表与数字字样（p.25）"),
        (26, "图：Berthold（贝特霍尔德体）字母表与数字字样（p.26）"),
        (27, "图：Times（泰晤士体）字母表与数字字样（p.27）"),
        (28, "图：Helvetica（赫尔维提卡体）字母表与数字字样（p.28）"),
        (29, "图：Univers（于尼韦尔体）字母表与数字字样（p.29）"),
    ],
    "09-width-of-column": [
        (31, "图：7 点无衬线字体、8 点行距的不同栏宽对比样张（p.31）"),
        (32, "图：8 点无衬线字体、9 点行距的不同栏宽对比样张（p.32）"),
        (33, "图：10 点无衬线字体、11 点行距的不同栏宽对比样张（p.33）"),
    ],
    "10-leading": [
        (35, "图：7 点无衬线字体在 8/9 点与 10/11 点行距下的对比样张（p.35）"),
        (36, "图：8 点与 10 点字体在不同行距下的对比样张（p.36）"),
        (37, "图：12 点与 14 点字体在不同行距下的对比样张（p.37）"),
        (38, "图：20 点字体在 24/28 点与 30/36 点行距下的对比样张（p.38）"),
    ],
    "12-page-numbers": [
        (42, "图：页码在版面中的位置示意（一）（p.42）"),
        (43, "图：页码的若干种设置方式（图 1–8）（p.43）"),
        (44, "图：页码设置方式续例（p.44）"),
    ],
    "13-body-and-display-faces": [
        (46, "图：标题与正文的若干种搭配方式（图 1–4）（p.46）"),
        (47, "图：标题与正文搭配方式续例（p.47）"),
    ],
    "16-8-grid-fields": [
        (75, "图：8 格网格系统版面编排草图（p.75）"),
    ],
    "17-20-grid-fields": [
        (80, "图：20 格网格系统图文编排方案（一）（p.80）"),
        (81, "图：20 格网格系统图文编排方案（二）（p.81）"),
        (82, "图：20 格网格系统图文编排方案（三）（p.82）"),
        (83, "图：20 格网格系统图文编排方案（四）（p.83）"),
        (84, "图：20 格网格系统图文编排方案（五）（p.84）"),
    ],
    "18-32-grid-fields": [
        (92, "图：32 格网格系统图文编排方案（一）（p.92）"),
        (93, "图：32 格网格系统图文编排方案（二）（p.93）"),
        (94, "图：32 格网格系统图文编排方案（三）（p.94）"),
        (95, "图：32 格网格系统图文编排方案（四）（p.95）"),
    ],
    "20-illustration-in-the-grid": [
        (100, "图：网格系统中的插图与文字排印样张（p.100）"),
    ],
    "21-solid-tint-in-the-grid": [
        (102, "图：网格系统中的色块应用样张（一）（p.102）"),
        (103, "图：网格系统中的色块应用样张（二）（p.103）"),
    ],
}

# 模板 B：整页排印样张（无底部中文解说，裁取完整版心 y=100..850）
TEMPLATE_B_PAGES = {
    "16-8-grid-fields": [
        (74, "图：8 格网格系统整页图文排印示范（p.74）"),
    ],
    "17-20-grid-fields": [
        (78, "图：20 格网格系统整页文字排印示范（p.78）"),
        (79, "图：20 格网格系统整页图文排印示范（p.79）"),
    ],
    "18-32-grid-fields": [
        (89, "图：32 格网格系统整页文字排印示范（p.89）"),
        (90, "图：32 格网格系统整页图文排印示范（一）（p.90）"),
        (91, "图：32 格网格系统整页图文排印示范（二）（p.91）"),
    ],
}


def crop_specimen_band(png_path: Path, out_webp: Path, y_top_norm: int, y_bot_norm: int) -> tuple[int, int]:
    """从高清中文扫描页裁取指定纵向带内的非白内容区域，并保留干净留白。"""
    img = Image.open(png_path).convert("RGB")
    w, h = img.size
    # 横向避开页边页码（左侧 <145 或右侧 >855 偶有孤立页码，但样张主体在 145..865）
    x1 = int(w * 0.145)
    x2 = int(w * 0.865)
    y1 = int(h * (y_top_norm / 1000.0))
    y2 = int(h * (y_bot_norm / 1000.0))
    sub = img.crop((x1, y1, x2, y2))

    # 自动裁剪多余白边，保留 20px 均匀内边距
    arr = np.asarray(sub)
    non_white = np.any(arr < 245, axis=2)
    ys, xs = np.where(non_white)
    if len(xs) > 0 and len(ys) > 0:
        pad = 20
        cx1 = max(0, int(xs.min()) - pad)
        cy1 = max(0, int(ys.min()) - pad)
        cx2 = min(sub.width, int(xs.max()) + pad)
        cy2 = min(sub.height, int(ys.max()) + pad)
        sub = sub.crop((cx1, cy1, cx2, cy2))

    # 限制最大宽度 1100px 控制体积同时保持字迹锐利
    if sub.width > 1100:
        ratio = 1100 / sub.width
        sub = sub.resize((1100, int(sub.height * ratio)), Image.Resampling.LANCZOS)

    out_webp.parent.mkdir(parents=True, exist_ok=True)
    sub.save(out_webp, format="WEBP", quality=86, method=4)
    return sub.size


def is_zh_commentary(text: str) -> bool:
    """判断一个文本块是否是真正的中文解说（而非德文/拉丁文样张或标尺刻度）。"""
    zh_cnt = len(re.findall(r"[\u4e00-\u9fff]", text))
    lat_cnt = len(re.findall(r"[A-Za-z]", text))
    if zh_cnt < 4:
        return False
    # 如果拉丁字母远超中文，通常是混入样张的德文行
    if lat_cnt > zh_cnt * 2.5 and lat_cnt > 25:
        return False
    # 排除标尺顶部的短小标题（已经在图里）
    if text.strip() in ("排版的度量单位名称", "页码的若干种设置方式", "标题的若干种设置方式"):
        return False
    return True


def stitch_bottom_zh_blocks(blocks: list[dict]) -> list[dict]:
    """把同一页底部多栏中文解说按阅读顺序自然拼接为连贯段落，并清理混入的标尺/外文碎片。"""
    clean_texts = []
    for b in blocks:
        t = b.get("text", "").strip()
        if not t:
            continue
        # 剥离 p018 混入的 point point... 和 厘米cm 前缀
        t = re.sub(r"^(?:point\s+){2,}poin(?:t)?", "", t).strip()
        t = re.sub(r"^厘米\s*cm", "", t).strip()
        t = re.sub(r"^字号从\s*6\s*点到\s*60\s*点的\s*Helvetica", "", t).strip()
        if not is_zh_commentary(t):
            continue
        clean_texts.append(t)

    # 合并跨栏断裂句（上一段末尾无句末标点且下一段不是独立小标题）
    merged = []
    for t in clean_texts:
        if merged and not re.search(r"[。！？：；…”）》]$", merged[-1]) and len(merged[-1]) > 8:
            merged[-1] = merged[-1] + t
        else:
            merged.append(t)

    return [
        {
            "order": idx + 1,
            "type": "paragraph",
            "text": txt,
            "continues_from_prev_page": False,
            "continues_to_next_page": False,
        }
        for idx, txt in enumerate(merged)
    ]


def rebuild_specimen_chapters():
    """更新 11 个排印样张章的 JSON 与裁图，然后重跑 05_clean_and_build_md.py。"""
    touched_chapters = sorted(set(TEMPLATE_A_PAGES.keys()) | set(TEMPLATE_B_PAGES.keys()))

    for cid in touched_chapters:
        fig_dir = PROJECT_ROOT / "docs" / "public" / "images" / "figures" / "shared" / cid
        ocr_dir = PROJECT_ROOT / "workspace" / "ocr" / "zh" / cid
        ren_dir = PROJECT_ROOT / "workspace" / "rendered" / "zh" / cid

        # Template A pages
        for bp, caption in TEMPLATE_A_PAGES.get(cid, []):
            png_path = ren_dir / f"p{bp:03d}.png"
            jf = ocr_dir / f"p{bp:03d}.json"
            if not png_path.exists() or not jf.exists():
                continue
            fig_id = f"fig-p{bp:03d}-spec"
            out_webp = fig_dir / f"{fig_id}.webp"
            w, h = crop_specimen_band(png_path, out_webp, 240, 695)
            print(f"[SPEC-A] {cid} p.{bp} -> {out_webp.name} ({w}x{h})")

            data = json.loads(jf.read_text(encoding="utf-8"))
            # 仅保留真正的中文解说块（去掉所有德文样张块），并将样张图排在解说之前或一起
            zh_blocks = stitch_bottom_zh_blocks(data.get("blocks", []))
            fig_block = {
                "order": len(zh_blocks) + 1,
                "type": "figure_ref",
                "figure_id": fig_id,
            }
            data["blocks"] = zh_blocks + [fig_block]
            data["figures"] = [
                {
                    "id": fig_id,
                    "bbox_norm_1000": [145, 240, 865, 695],
                    "caption": caption,
                    "contains_language_text": False,
                    "is_shared": True,
                }
            ]
            jf.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

        # Template B pages (full-page specimen)
        for bp, caption in TEMPLATE_B_PAGES.get(cid, []):
            png_path = ren_dir / f"p{bp:03d}.png"
            jf = ocr_dir / f"p{bp:03d}.json"
            if not png_path.exists() or not jf.exists():
                continue
            fig_id = f"fig-p{bp:03d}-spec"
            out_webp = fig_dir / f"{fig_id}.webp"
            w, h = crop_specimen_band(png_path, out_webp, 95, 865)
            print(f"[SPEC-B] {cid} p.{bp} -> {out_webp.name} ({w}x{h})")

            data = json.loads(jf.read_text(encoding="utf-8"))
            data["blocks"] = [
                {
                    "order": 1,
                    "type": "figure_ref",
                    "figure_id": fig_id,
                }
            ]
            data["figures"] = [
                {
                    "id": fig_id,
                    "bbox_norm_1000": [145, 95, 865, 865],
                    "caption": caption,
                    "contains_language_text": False,
                    "is_shared": True,
                }
            ]
            jf.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

        # 重跑 05_clean_and_build_md.py 生成干净的中文 Markdown
        res = subprocess.run(
            [sys.executable, "pipeline/05_clean_and_build_md.py", "--chapter", cid, "--lang", "zh"],
            cwd=PROJECT_ROOT,
        )
        if res.returncode != 0:
            raise SystemExit(f"重建 {cid} 失败")

    # 额外清理第 18 章 p087 混入的德文样张块（如果有）
    p87 = PROJECT_ROOT / "workspace" / "ocr" / "zh" / "18-32-grid-fields" / "p087.json"
    if p87.exists():
        d87 = json.loads(p87.read_text(encoding="utf-8"))
        d87["blocks"] = stitch_bottom_zh_blocks(d87.get("blocks", []))
        p87.write_text(json.dumps(d87, ensure_ascii=False, indent=2), encoding="utf-8")
        subprocess.run(
            [sys.executable, "pipeline/05_clean_and_build_md.py", "--chapter", "18-32-grid-fields", "--lang", "zh"],
            cwd=PROJECT_ROOT,
        )


def apply_left_text_right_figure_layout(md_path: Path) -> bool:
    """将含 <figure> 的章节 Markdown 自动组织为左文右图（.book-spread）双栏对照块。"""
    text = md_path.read_text(encoding="utf-8")
    if "<figure" not in text:
        return False
    # 避免重复包裹
    if 'class="book-spread"' in text:
        return False

    # 拆分头部（frontmatter + script + # H1）、主体、底部（OriginalPagePreview）
    m_head = re.match(r"^(---[\s\S]*?---\s*(?:<script[\s\S]*?</script>\s*)?# [^\n]+\n+)", text)
    if not m_head:
        return False
    head = m_head.group(1)
    rest = text[m_head.end():]

    m_tail = re.search(r"(\n*<OriginalPagePreview[\s\S]*?/>\s*)$", rest)
    if m_tail:
        body = rest[:m_tail.start()].strip()
        tail = m_tail.group(1)
    else:
        body = rest.strip()
        tail = "\n"

    # 按 <figure ...>...</figure> 切分为文本段和连续图组
    tokens = re.split(r"(<figure[\s\S]*?</figure>)", body)
    items = []
    for tok in tokens:
        s = tok.strip()
        if not s:
            continue
        if s.startswith("<figure"):
            items.append(("fig", s))
        else:
            items.append(("txt", s))

    # 将相邻的 (txt, [fig, fig, ...]) 配对为 .book-spread；
    # 若页面开头直接出现 fig 且没有前置 txt，或结尾是纯 txt，则保持自然呈现
    out_blocks = []
    i = 0
    while i < len(items):
        kind, content = items[i]
        if kind == "txt":
            # 看看紧跟其后有没有连续的 figure
            figs = []
            j = i + 1
            while j < len(items) and items[j][0] == "fig":
                figs.append(items[j][1])
                j += 1
            if figs:
                # 优先按原书纯文字页 -> 图文页的逻辑分界标记 <!-- spread-break --> 切分，
                # 彻底避免在句子中间或「图例标题与解说」之间盲切！
                intro_paras = []
                side_paras = []
                if "<!-- spread-break -->" in content:
                    before_brk, after_brk = content.rsplit("<!-- spread-break -->", 1)
                    intro_paras = [p.strip() for p in re.split(r"\n\n+", before_brk.replace("<!-- spread-break -->", "")) if p.strip()]
                    side_paras = [p.strip() for p in re.split(r"\n\n+", after_brk) if p.strip()]
                    if not side_paras and intro_paras:
                        # 绝不把译者注单独拉进左文右图左栏
                        if not re.match(r'^(?:>\s*)?\d+\.?\s*译者注', intro_paras[-1]):
                            side_paras = [intro_paras.pop()]
                else:
                    paras = [p.strip() for p in re.split(r"\n\n+", content) if p.strip()]
                    split_idx = 0
                    if len(paras) >= 4 and sum(len(p) for p in paras) > 900:
                        for cand in range(1, len(paras)):
                            p_cur = paras[cand]
                            p_prev = paras[cand - 1]
                            if (
                                re.match(r"^(?:图\s*\d|在图\s*\d|如图\s*\d|左页|右图|图表中|Fig\.|In\s+Fig\.|The\s+diagram)", p_cur)
                                and re.search(r'[。！？…”」》.!?”"]$', p_prev)
                                and len(p_prev) >= 30
                            ):
                                split_idx = cand
                                break
                    intro_paras = paras[:split_idx]
                    side_paras = paras[split_idx:]

                if intro_paras:
                    out_blocks.append("\n\n".join(intro_paras))

                grid_cls = "spread-media multi-grid" if len(figs) >= 2 else "spread-media"
                figs_html = "\n\n".join(figs)
                side_md = "\n\n".join(side_paras)
                spread_html = (
                    '<div class="book-spread">\n'
                    '<div class="spread-text">\n\n'
                    f"{side_md}\n\n"
                    "</div>\n"
                    f'<div class="{grid_cls}">\n\n'
                    f"{figs_html}\n\n"
                    "</div>\n"
                    "</div>"
                )
                out_blocks.append(spread_html)
                i = j
            else:
                clean_content = re.sub(r"\n*<!-- spread-break -->\n*", "\n\n", content).strip()
                if clean_content:
                    out_blocks.append(clean_content)
                i += 1
        else:
            # 连续独立图（无前置解说文字）
            figs = [content]
            j = i + 1
            while j < len(items) and items[j][0] == "fig":
                figs.append(items[j][1])
                j += 1
            if len(figs) >= 2:
                out_blocks.append('<div class="figure-gallery">\n\n' + "\n\n".join(figs) + "\n\n</div>")
            else:
                out_blocks.append(figs[0])
            i = j

    new_text = head + "\n\n".join(out_blocks) + "\n" + tail.lstrip("\n")
    md_path.write_text(new_text, encoding="utf-8")
    return True


def main():
    print("=== Step 1: 重建 11 个排印样张章（高清样张插图 + 纯净中文解说） ===")
    rebuild_specimen_chapters()

    print("\n=== Step 2: 运行全书中文错别字校对 ===")
    subprocess.run([sys.executable, "pipeline/06_proofread.py", "--lang", "zh"], cwd=PROJECT_ROOT, check=True)

    print("\n=== Step 3: 为全书含插图章节套用「左文右图」（.book-spread）排版 ===")
    count = 0
    for folder in [PROJECT_ROOT / "docs" / "chapters", PROJECT_ROOT / "docs" / "en" / "chapters"]:
        for md in sorted(folder.glob("*.md")):
            if apply_left_text_right_figure_layout(md):
                count += 1
    print(f"[DONE] 已为 {count} 个图文章节启用左文右图排版。")


if __name__ == "__main__":
    main()
