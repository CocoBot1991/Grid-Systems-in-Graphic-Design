#!/usr/bin/env python3
"""
根据页面图例定位 JSON（遵循 specs/schema.json），
从高清渲染页按 bbox_norm_1000 精准裁切图例并输出为高画质 WebP。
当 contains_language_text=false 时输出到 shared/{chapter_id}/，供中英文版共用最清晰图源。
"""
import argparse
import json
import os
from PIL import Image, ImageChops

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def auto_trim_excess_margin(im: Image.Image, pad_px: int = 14, threshold: int = 245) -> Image.Image:
    """温和修剪多余纯白外缘，保留统一呼吸边距，不误切细网格线与外边框。"""
    gray = im.convert("L")
    bw = gray.point(lambda x: 0 if x < threshold else 255, "L")
    inv = ImageChops.invert(bw)
    bbox = inv.getbbox()
    if not bbox:
        return im
    left = max(0, bbox[0] - pad_px)
    top = max(0, bbox[1] - pad_px)
    right = min(im.width, bbox[2] + pad_px)
    bottom = min(im.height, bbox[3] + pad_px)
    return im.crop((left, top, right, bottom))


def crop_page_figures(lang: str, chapter_id: str, book_page: int, figures: list, auto_trim: bool = True):
    if not figures:
        return []
    outputs = []

    for fig in figures:
        is_shared = not fig.get("contains_language_text", True)
        src_lang = "zh" if is_shared else lang
        src_png = os.path.join(
            PROJECT_ROOT, "workspace", "rendered", src_lang, chapter_id, f"p{book_page:03d}.png"
        )
        if not os.path.exists(src_png):
            raise FileNotFoundError(f"找不到渲染源图: {src_png}")

        img = Image.open(src_png)
        w, h = img.size

        ymin, xmin, ymax, xmax = fig["bbox_norm_1000"]
        left = max(0, int(xmin / 1000.0 * w))
        top = max(0, int(ymin / 1000.0 * h))
        right = min(w, int(xmax / 1000.0 * w))
        bottom = min(h, int(ymax / 1000.0 * h))

        cropped = img.crop((left, top, right, bottom))
        if auto_trim and src_lang == "zh":
            cropped = auto_trim_excess_margin(cropped, pad_px=14)

        bucket = "shared" if is_shared else lang
        out_dir = os.path.join(PROJECT_ROOT, "docs", "public", "images", "figures", bucket, chapter_id)
        os.makedirs(out_dir, exist_ok=True)

        out_path = os.path.join(out_dir, f"{fig['id']}.webp")
        cropped.save(out_path, format="WEBP", quality=92, method=6)
        outputs.append(out_path)
        print(f"Cropped {fig['id']} ({src_lang}) -> {out_path} ({cropped.width}x{cropped.height})")
    return outputs


def crop_from_json(json_path: str, auto_trim: bool = True):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    lang = data["lang"]
    chapter_id = data["chapter_id"]
    if "pages" in data:
        for page in data["pages"]:
            crop_page_figures(lang, chapter_id, page["book_page"], page.get("figures", []), auto_trim=auto_trim)
    else:
        crop_page_figures(lang, chapter_id, data["book_page"], data.get("figures", []), auto_trim=auto_trim)


def main():
    parser = argparse.ArgumentParser(description="按 OCR JSON 裁切图例")
    parser.add_argument("--json", required=True, help="JSON 文件路径或目录")
    parser.add_argument("--no-trim", action="store_true", help="禁用自动微修白边")
    args = parser.parse_args()

    if os.path.isdir(args.json):
        for fn in sorted(os.listdir(args.json)):
            if fn.endswith(".json"):
                crop_from_json(os.path.join(args.json, fn), auto_trim=not args.no_trim)
    else:
        crop_from_json(args.json, auto_trim=not args.no_trim)


if __name__ == "__main__":
    main()
