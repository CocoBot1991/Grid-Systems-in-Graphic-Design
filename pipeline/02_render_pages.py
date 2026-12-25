#!/usr/bin/env python3
"""
将指定章节或书本页码范围的 PDF 页面渲染为高清 PNG，
供 Gemini 视觉解析（OCR + 图例框定位）以及可选的原书排版预览图生成使用。
"""
import argparse
import json
import os
import pypdfium2 as pdfium

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_PATH = os.path.join(PROJECT_ROOT, "specs", "chapters.json")

PDF_PATHS = {
    "zh": "/Users/coco/AAAcoco/美术/平面设计中的网格系统 (（瑞士）约瑟夫·米勒·布罗克曼) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "en": "/Users/coco/AAAcoco/美术/Grid Systems in Graphic Design - Raster systeme für die visuelle Gestaltung (Josef Müller-Brockmann) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
}


def load_spec():
    with open(CHAPTERS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def render_pages(chapter_id: str, lang: str, scale: float = 2.5, save_preview_webp: bool = True):
    spec = load_spec()
    offset = spec["book"]["pdf_offsets"][lang]
    chapter = next((c for c in spec["chapters"] if c["id"] == chapter_id), None)
    if not chapter:
        raise ValueError(f"未找到章节: {chapter_id}")

    pdf_path = PDF_PATHS[lang]
    doc = pdfium.PdfDocument(pdf_path)

    out_dir = os.path.join(PROJECT_ROOT, "workspace", "rendered", lang, chapter_id)
    os.makedirs(out_dir, exist_ok=True)

    preview_dir = os.path.join(PROJECT_ROOT, "docs", "public", "images", "original-pages", lang)
    if save_preview_webp:
        os.makedirs(preview_dir, exist_ok=True)

    rendered = []
    for book_p in range(chapter["book_page_start"], chapter["book_page_end"] + 1):
        pdf_p = book_p + offset
        if pdf_p < 1 or pdf_p > len(doc):
            print(f"[WARN] {lang} book p.{book_p} -> pdf p.{pdf_p} 超出范围")
            continue
        img = doc[pdf_p - 1].render(scale=scale).to_pil()
        png_path = os.path.join(out_dir, f"p{book_p:03d}.png")
        img.save(png_path)

        if save_preview_webp:
            # 预览图限制最大宽度 1200px，转 WebP 控制仓库体积
            preview_img = img.copy()
            if preview_img.width > 1200:
                ratio = 1200 / preview_img.width
                preview_img = preview_img.resize((1200, int(preview_img.height * ratio)))
            webp_path = os.path.join(preview_dir, f"p{book_p:03d}.webp")
            preview_img.save(webp_path, format="WEBP", quality=82, method=6)

        rendered.append((book_p, pdf_p, png_path, img.size))
        print(f"Rendered {lang} book p.{book_p} (PDF p.{pdf_p}) -> {png_path} ({img.size[0]}x{img.size[1]})")

    return rendered


def main():
    parser = argparse.ArgumentParser(description="按章节渲染 PDF 扫描页")
    parser.add_argument("--chapter", required=True, help="章节 ID，例如 11-margin-proportions")
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    parser.add_argument("--scale", type=float, default=2.5, help="渲染倍率（中文默认 2.5，英文扫描件分辨率高可设为 1.8）")
    parser.add_argument("--no-preview", action="store_true", help="不生成原书排版预览 WebP")
    args = parser.parse_args()

    langs = ["zh", "en"] if args.lang == "both" else [args.lang]
    for l in langs:
        s = 1.8 if (l == "en" and args.scale == 2.5) else args.scale
        render_pages(args.chapter, l, scale=s, save_preview_webp=not args.no_preview)


if __name__ == "__main__":
    main()
