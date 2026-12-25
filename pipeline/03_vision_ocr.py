#!/usr/bin/env python3
"""
调用 Gemini 多模态 API 对已渲染的扫描页进行版面解析、OCR 与图例 Bounding Box 定位，
按 specs/schema.json 协议输出到 workspace/ocr/{lang}/{chapter_id}/p{book_page:03d}.json。
支持断点续跑（已存在 JSON 的页自动跳过）。

使用方式：
  export GEMINI_API_KEY="你的Key"
  pip install google-genai pillow
  python3 pipeline/03_vision_ocr.py --chapter 11-margin-proportions --lang both
"""
import argparse
import json
import os
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_PATH = PROJECT_ROOT / "specs" / "chapters.json"
SCHEMA_PATH = PROJECT_ROOT / "specs" / "schema.json"

SYSTEM_PROMPT = """你是专业的书籍数字化与版面解析助手，正在处理 Josef Müller-Brockmann 的《平面设计中的网格系统 / Grid Systems in Graphic Design》扫描页。
请严格输出符合 JSON Schema 的纯 JSON（不要包裹在 markdown 代码块中）：
1. 按正常阅读顺序提取本页正文、标题、小标题、脚注、图注，放入 blocks 数组。
2. 如果是英文原版（lang=en），页面通常为左栏英文、右栏德文，请**只提取英文内容，彻底忽略德文栏**、页眉和孤立页码。
3. 修复行尾连字符断词，合并同一自然段内的硬换行；若段落从上一页延续或延续到下一页，分别标记 continues_from_prev_page / continues_to_next_page。
4. 对本页所有网格示意图、版面范例、照片或插图，在 figures 数组中给出精准的归一化坐标 bbox_norm_1000: [ymin, xmin, ymax, xmax]（0~1000整数），紧贴图例最外边框并留约 1% 白边，切勿包含周围正文段落或上方独立小标题。
5. 若图例内部不含中/英文标注文字（仅有数字、箭头、线条或纯摄影图），将 contains_language_text 设为 false，否则设为 true。
6. 在 blocks 中对应图文阅读位置插入 {"type": "figure_ref", "figure_id": "fig-pXXX-01"}。
"""


def parse_single_page(client, model: str, img_path: Path, lang: str, chapter_id: str, book_page: int, pdf_page: int):
    from PIL import Image
    img = Image.open(img_path)
    user_prompt = (
        f"请解析这一页扫描件：lang={lang}, chapter_id={chapter_id}, "
        f"book_page={book_page}, pdf_page={pdf_page}。"
        "严格返回 JSON 对象，包含 lang, chapter_id, book_page, pdf_page, blocks, figures。"
    )
    resp = client.models.generate_content(
        model=model,
        contents=[SYSTEM_PROMPT, user_prompt, img],
        config={"response_mime_type": "application/json", "temperature": 0.1},
    )
    return json.loads(resp.text)


def main():
    parser = argparse.ArgumentParser(description="使用 Gemini API 对章节扫描页进行视觉 OCR 与图例定位")
    parser.add_argument("--chapter", required=True, help="章节 ID，例如 11-margin-proportions")
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    parser.add_argument("--model", default="gemini-2.5-flash", help="Gemini 模型名")
    parser.add_argument("--force", action="store_true", help="强制覆盖已有 JSON")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("请先设置环境变量 GEMINI_API_KEY")

    from google import genai
    client = genai.Client(api_key=api_key)

    spec = json.loads(CHAPTERS_PATH.read_text(encoding="utf-8"))
    chapter = next((c for c in spec["chapters"] if c["id"] == args.chapter), None)
    if not chapter:
        raise ValueError(f"未找到章节: {args.chapter}")

    langs = ["zh", "en"] if args.lang == "both" else [args.lang]
    for lang in langs:
        offset = spec["book"]["pdf_offsets"][lang]
        render_dir = PROJECT_ROOT / "workspace" / "rendered" / lang / args.chapter
        out_dir = PROJECT_ROOT / "workspace" / "ocr" / lang / args.chapter
        out_dir.mkdir(parents=True, exist_ok=True)

        for book_p in range(chapter["book_page_start"], chapter["book_page_end"] + 1):
            out_json = out_dir / f"p{book_p:03d}.json"
            if out_json.exists() and not args.force:
                print(f"[SKIP] 已存在: {out_json}")
                continue
            img_path = render_dir / f"p{book_p:03d}.png"
            if not img_path.exists():
                print(f"[WARN] 未找到渲染图，请先运行 02_render_pages.py: {img_path}")
                continue

            print(f"[OCR] {lang} {args.chapter} p.{book_p} ...")
            data = parse_single_page(client, args.model, img_path, lang, args.chapter, book_p, book_p + offset)
            out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            time.sleep(0.5)


if __name__ == "__main__":
    main()
