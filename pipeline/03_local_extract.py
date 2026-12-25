#!/usr/bin/env python3
"""
免 API Key 本地离线提取脚本：
- 中文版（zh）：调用 macOS 原生 Apple Vision（workspace/vision_ocr_bin）识别文字与坐标，
  并基于渲染图自动检测网格图/插图边界框（bbox_norm_1000）。
- 英文版（en）：直接用 pdfplumber 提取原版 PDF 内置文本层，按坐标自动过滤右半页德语栏与页眉页码，
  同时自动关联同页中文高清图源（shared/）与对应英文图注。

产出完全遵循 specs/schema.json，供 04_crop_figures.py 和 05_clean_and_build_md.py 消费。
"""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_PATH = PROJECT_ROOT / "specs" / "chapters.json"
VISION_SWIFT = PROJECT_ROOT / "pipeline" / "vision_ocr.swift"
VISION_BIN = PROJECT_ROOT / "workspace" / "vision_ocr_bin"

EN_PDF = "/Users/coco/AAAcoco/美术/Grid Systems in Graphic Design - Raster systeme für die visuelle Gestaltung (Josef Müller-Brockmann) (z-library.sk, 1lib.sk, z-lib.sk).pdf"


def ensure_vision_binary() -> Path:
    if not VISION_BIN.exists():
        VISION_BIN.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["swiftc", "-O", str(VISION_SWIFT), "-o", str(VISION_BIN)], check=True)
    return VISION_BIN


def detect_figures_from_zh_page(png_path: Path, text_boxes_norm: list[list[int]] | None = None) -> list[list[int]]:
    """
    在白底高清中文渲染页上自动检测大尺寸图例/网格示意图区域，
    返回按从上到下、从左到右排序的 [ymin, xmin, ymax, xmax]（0~1000 归一化）。
    """
    img = Image.open(png_path).convert("L")
    w, h = img.size
    # 下采样到宽 600px 并以 2x2 像素为单元，避免正文相邻行粘连，同时完整保留细网格边框
    scale = 600.0 / w
    sw, sh = 600, int(h * scale)
    small = np.array(img.resize((sw, sh), Image.Resampling.BILINEAR))

    # 非白像素掩码（涵盖浅灰网格线与红箭头灰度）
    mask = small < 240

    # 屏蔽已知文字行（如果有）
    if text_boxes_norm:
        for ymin, xmin, ymax, xmax in text_boxes_norm:
            y0 = max(0, int(ymin / 1000.0 * sh) - 2)
            y1 = min(sh, int(ymax / 1000.0 * sh) + 2)
            x0 = max(0, int(xmin / 1000.0 * sw) - 2)
            x1 = min(sw, int(xmax / 1000.0 * sw) + 2)
            mask[y0:y1, x0:x1] = False

    # 2x2 细粒度网格：单行文字高度仅 ~1.5%，不会粘连成大片区域；图例边框/插图则完整连通
    gh, gw = sh // 2, sw // 2
    grid = mask[: gh * 2, : gw * 2].reshape(gh, 2, gw, 2).any(axis=(1, 3))

    visited = np.zeros_like(grid, dtype=bool)
    boxes = []
    for r in range(gh):
        for c in range(gw):
            if not grid[r, c] or visited[r, c]:
                continue
            stack = [(r, c)]
            visited[r, c] = True
            rmin = rmax = r
            cmin = cmax = c
            while stack:
                cr, cc = stack.pop()
                if cr < rmin: rmin = cr
                if cr > rmax: rmax = cr
                if cc < cmin: cmin = cc
                if cc > cmax: cmax = cc
                for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    nr, nc = cr + dr, cc + dc
                    if 0 <= nr < gh and 0 <= nc < gw and grid[nr, nc] and not visited[nr, nc]:
                        visited[nr, nc] = True
                        stack.append((nr, nc))
            bw_norm = (cmax - cmin + 1) / gw * 1000.0
            bh_norm = (rmax - rmin + 1) / gh * 1000.0
            if bw_norm >= 180 and bh_norm >= 160:
                ymin = max(0, int(rmin / gh * 1000) - 5)
                xmin = max(0, int(cmin / gw * 1000) - 5)
                ymax = min(1000, int((rmax + 1) / gh * 1000) + 5)
                xmax = min(1000, int((cmax + 1) / gw * 1000) + 5)
                boxes.append([ymin, xmin, ymax, xmax])

    # 过滤被外框完全包含的嵌套子框（例如页边框内部的网格内框）
    filtered = []
    for i, a in enumerate(boxes):
        contained = False
        for j, b in enumerate(boxes):
            if i != j and b[0] <= a[0] and b[1] <= a[1] and b[2] >= a[2] and b[3] >= a[3]:
                contained = True
                break
        if not contained:
            filtered.append(a)

    # 按行（y 接近视为同一行）再按左到右排序
    filtered.sort(key=lambda b: (b[0] // 120, b[1]))
    return filtered


def cluster_columns(lines: list[dict], x_gap_thresh: int = 35) -> list[list[dict]]:
    """根据 x0 区间将文字行聚类为从左到右的竖栏，每栏内按 y0 升序排列。"""
    if not lines:
        return []
    # 先按 xmin 排序聚类
    sorted_by_x = sorted(lines, key=lambda l: l["bbox"][1])
    columns: list[list[dict]] = []
    for ln in sorted_by_x:
        placed = False
        lx0, lx1 = ln["bbox"][1], ln["bbox"][3]
        for col in columns:
            cx0 = min(item["bbox"][1] for item in col)
            cx1 = max(item["bbox"][3] for item in col)
            # 若水平投影有显著重叠或左边界非常接近，归入同一栏
            overlap = min(lx1, cx1) - max(lx0, cx0)
            if overlap > 25 or abs(lx0 - cx0) <= x_gap_thresh:
                col.append(ln)
                placed = True
                break
        if not placed:
            columns.append([ln])

    columns.sort(key=lambda col: min(item["bbox"][1] for item in col))
    for col in columns:
        col.sort(key=lambda item: (item["bbox"][0], item["bbox"][1]))
    return columns


def lines_to_paragraphs(columns: list[list[dict]], lang: str) -> list[dict]:
    """将分栏文字行合并为自然段，检测段首缩进或较大行距作为分段依据。"""
    blocks = []
    for col in columns:
        if not col:
            continue
        col_left = min(l["bbox"][1] for l in col)
        line_heights = [max(8, l["bbox"][2] - l["bbox"][0]) for l in col]
        med_h = sorted(line_heights)[len(line_heights) // 2]

        cur_lines: list[str] = []
        prev_y1 = None
        for idx, ln in enumerate(col):
            txt = ln["text"].strip()
            if not txt:
                continue
            y0, x0, y1, x1 = ln["bbox"]
            is_new_para = False
            if idx > 0:
                v_gap = y0 - prev_y1
                indented = (x0 - col_left) >= (18 if lang == "zh" else 14)
                if v_gap > med_h * 0.9 or indented:
                    is_new_para = True
            if is_new_para and cur_lines:
                blocks.append({"type": "paragraph", "text": "\n".join(cur_lines)})
                cur_lines = [txt]
            else:
                cur_lines.append(txt)
            prev_y1 = y1
        if cur_lines:
            para_text = "\n".join(cur_lines)
            # 若上一栏末尾未以句末标点结束，则自动拼接到上一栏末段（跨栏续段）
            if blocks and blocks[-1]["type"] == "paragraph":
                prev_txt = blocks[-1]["text"].rstrip()
                end_pat = r"[。！？…”」》]$" if lang == "zh" else r'[.!?:\"\']$'
                if not re.search(end_pat, prev_txt):
                    blocks[-1]["text"] = prev_txt + ("\n" if lang == "en" else "") + para_text
                    continue
            blocks.append({"type": "paragraph", "text": para_text})
    return blocks


def extract_en_page(pdf_page_obj, chapter: dict, book_page: int, pdf_page: int, zh_png: Path, fig_start_index: int = 1) -> dict:
    """用 pdfplumber 提取英文原版左半页（过滤右半页德语栏），并关联高清图例。"""
    w, h = float(pdf_page_obj.width), float(pdf_page_obj.height)
    words = pdf_page_obj.extract_words(keep_blank_chars=False, use_text_flow=False)

    # 先按 y 聚合为行，同时严格只保留左半页（英文栏：x_center < 48.5% 宽度）
    en_words = []
    for wd in words:
        xc = (wd["x0"] + wd["x1"]) / 2.0 / w * 1000.0
        yc = (wd["top"] + wd["bottom"]) / 2.0 / h * 1000.0
        txt = wd["text"].strip()
        if not txt:
            continue
        # 过滤右半页德语栏
        if xc >= 485:
            continue
        # 过滤孤立印刷页码（如左侧边缘单独的数字）
        if txt.isdigit() and (xc < 65 or (yc > 680 and int(txt) == book_page)):
            continue
        # 过滤顶部眉题（与章名相同且在 y < 95）
        if yc < 95 and txt.lower() in chapter["title_en"].lower().split():
            continue
        en_words.append({
            "text": txt,
            "bbox": [
                int(wd["top"] / h * 1000),
                int(wd["x0"] / w * 1000),
                int(wd["bottom"] / h * 1000),
                int(wd["x1"] / w * 1000),
            ],
        })

    # 将同一 y 行、水平相近的词拼成行（避免把双栏同行拼到一起）
    en_words.sort(key=lambda item: (item["bbox"][0], item["bbox"][1]))
    raw_lines: list[dict] = []
    for wd in en_words:
        wy0, wx0, wy1, wx1 = wd["bbox"]
        placed = False
        for ln in reversed(raw_lines[-8:]):
            ly0, lx0, ly1, lx1 = ln["bbox"]
            if abs(wy0 - ly0) <= 8 and 0 <= (wx0 - lx1) <= 22:
                ln["text"] += " " + wd["text"]
                ln["bbox"] = [min(ly0, wy0), min(lx0, wx0), max(ly1, wy1), max(lx1, wx1)]
                placed = True
                break
        if not placed:
            raw_lines.append({"text": wd["text"], "bbox": list(wd["bbox"])})

    # 过滤掉纯图号小数字（如紧贴图底部的 "1", "2", "3", "4"）
    fig_boxes = detect_figures_from_zh_page(zh_png) if zh_png.exists() else []
    figures = []
    caption_candidates = []
    body_lines = []

    for ln in raw_lines:
        txt = ln["text"].strip()
        y0, x0, y1, x1 = ln["bbox"]
        # 过滤落在图例框内部的标注噪点及单字母孤立噪点
        xc, yc = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        if any((b[0] - 15) <= yc <= (b[2] + 15) and (b[1] - 15) <= xc <= (b[3] + 15) for b in fig_boxes):
            continue
        if re.fullmatch(r"[<>^v\d.,\s]+", txt) or (len(txt) <= 2 and not txt.lower() in {"a", "i"}):
            continue
        # 位于图上方紧邻区域（y 在 200~280 之间）视为英文图题
        if fig_boxes and 190 <= y0 <= 290 and len(txt) < 70:
            caption_candidates.append(ln)
            continue
        body_lines.append(ln)

    # 补充识别第二列（右侧图上方）的英文图题（例如 en/p040.png 右图上方 "Functionally inadequate margins" 在 x=495~700）
    if fig_boxes:
        all_cap_words = []
        for wd in words:
            yc = (wd["top"] + wd["bottom"]) / 2.0 / h * 1000.0
            xc = (wd["x0"] + wd["x1"]) / 2.0 / w * 1000.0
            if 190 <= yc <= 290:
                all_cap_words.append({
                    "text": wd["text"].strip(),
                    "bbox": [
                        int(wd["top"] / h * 1000),
                        int(wd["x0"] / w * 1000),
                        int(wd["bottom"] / h * 1000),
                        int(wd["x1"] / w * 1000),
                    ],
                })
        # 按 x 区间粗分：左图英文题（x < 260），右图英文题（485 <= x < 720）
        left_cap = " ".join(w_["text"] for w_ in sorted(all_cap_words, key=lambda z: (z["bbox"][0] // 10, z["bbox"][1])) if w_["bbox"][1] < 260)
        right_cap = " ".join(w_["text"] for w_ in sorted(all_cap_words, key=lambda z: (z["bbox"][0] // 10, z["bbox"][1])) if 485 <= w_["bbox"][1] < 720)
        caps = [c for c in [left_cap.strip(), right_cap.strip()] if c]

        for idx, bbox in enumerate(fig_boxes):
            fig_id = f"fig-p{book_page:03d}-{idx+1:02d}"
            raw_cap = caps[idx] if idx < len(caps) else f"Illustration (p. {book_page})"
            fig_num = fig_start_index + idx
            cap = raw_cap if re.match(r"^(Fig\.?|Figure|Example)\s*\d+", raw_cap, re.I) else f"Fig. {fig_num}: {raw_cap}"
            figures.append({
                "id": fig_id,
                "bbox_norm_1000": bbox,
                "caption": cap,
                "kind": "grid_diagram",
                "contains_language_text": False,
            })

    cols = cluster_columns(body_lines, x_gap_thresh=30)
    blocks = []
    for fig in figures:
        blocks.append({"type": "figure_ref", "figure_id": fig["id"]})
    blocks.extend(lines_to_paragraphs(cols, "en"))

    # 检查跨页续接：若首段首字母小写则标记 continues_from_prev_page；若末段不以句末标点结尾则标记 continues_to_next_page
    para_blocks = [b for b in blocks if b["type"] == "paragraph"]
    if para_blocks:
        if para_blocks[0]["text"][0].islower():
            para_blocks[0]["continues_from_prev_page"] = True
        if not re.search(r'[.!?:"\']$', para_blocks[-1]["text"].strip()):
            para_blocks[-1]["continues_to_next_page"] = True

    return {
        "lang": "en",
        "chapter_id": chapter["id"],
        "book_page": book_page,
        "pdf_page": pdf_page,
        "blocks": blocks,
        "figures": figures,
    }


def extract_zh_page(png_path: Path, chapter: dict, book_page: int, pdf_page: int, fig_start_index: int = 1) -> dict:
    """调用 macOS 原生 Apple Vision 提取中文扫描页文字，并结合图像检测提取图例框。"""
    bin_path = ensure_vision_binary()
    res = subprocess.run([str(bin_path), str(png_path), "zh"], capture_output=True, text=True)
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(
            f"Apple Vision 识别失败（{res.stderr.strip()}）。请在 Mac 原生终端（Terminal.app）中运行本脚本。"
        )
    raw_lines = json.loads(res.stdout)
    text_boxes = [ln["bbox"] for ln in raw_lines]
    fig_boxes = detect_figures_from_zh_page(png_path, text_boxes_norm=text_boxes)

    figures = []
    caption_lines = []
    body_lines = []
    for ln in raw_lines:
        txt = ln["text"].strip()
        y0, x0, y1, x1 = ln["bbox"]
        if not txt:
            continue
        # 过滤落在图例框内部或紧邻边缘的标注噪点（如 <1> / K1 / ＜1V）
        xc, yc = (x0 + x1) / 2.0, (y0 + y1) / 2.0
        if any((b[0] - 12) <= yc <= (b[2] + 12) and (b[1] - 12) <= xc <= (b[3] + 12) for b in fig_boxes):
            continue
        # 过滤孤立页码、图内箭头符号与极短非汉字噪点
        if re.fullmatch(r"[<>＜＞^vVK\d.,\s]+", txt):
            continue
        # 过滤顶部章节眉题（即使 OCR 略有偏差如「贞边距」）
        if y0 < 165 and len(txt) <= 14:
            continue
        # 位于图上方紧邻区域的短文本视为中文图题
        if fig_boxes and 240 <= y0 <= 305 and len(txt) <= 24:
            caption_lines.append(ln)
            continue
        body_lines.append(ln)

    caption_lines.sort(key=lambda l: l["bbox"][1])
    for idx, bbox in enumerate(fig_boxes):
        fig_id = f"fig-p{book_page:03d}-{idx+1:02d}"
        raw_cap = caption_lines[idx]["text"].strip() if idx < len(caption_lines) else f"网格示意图（第 {book_page} 页）"
        fig_num = fig_start_index + idx
        cap = raw_cap if re.match(r"^图\s*\d+", raw_cap) else f"图 {fig_num}：{raw_cap}"
        figures.append({
            "id": fig_id,
            "bbox_norm_1000": bbox,
            "caption": cap,
            "kind": "grid_diagram",
            "contains_language_text": False,
        })

    cols = cluster_columns(body_lines, x_gap_thresh=30)
    blocks = []
    for fig in figures:
        blocks.append({"type": "figure_ref", "figure_id": fig["id"]})
    blocks.extend(lines_to_paragraphs(cols, "zh"))

    para_blocks = [b for b in blocks if b["type"] == "paragraph"]
    if para_blocks:
        if not re.search(r"[。！？…”」》]$", para_blocks[-1]["text"].strip()):
            para_blocks[-1]["continues_to_next_page"] = True

    return {
        "lang": "zh",
        "chapter_id": chapter["id"],
        "book_page": book_page,
        "pdf_page": pdf_page,
        "blocks": blocks,
        "figures": figures,
    }


def main():
    parser = argparse.ArgumentParser(description="免 API Key 本地离线提取中英文章节 JSON")
    parser.add_argument("--chapter", required=True, help="章节 ID（如 11-margin-proportions）或 all")
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    parser.add_argument("--force", action="store_true", help="覆盖已有 JSON")
    args = parser.parse_args()

    spec = json.loads(CHAPTERS_PATH.read_text(encoding="utf-8"))
    chapters = spec["chapters"] if args.chapter == "all" else [c for c in spec["chapters"] if c["id"] == args.chapter]
    if not chapters:
        raise SystemExit(f"未找到章节: {args.chapter}")

    langs = ["zh", "en"] if args.lang == "both" else [args.lang]
    en_pdf_handle = None
    if "en" in langs:
        import pdfplumber
        en_pdf_handle = pdfplumber.open(EN_PDF)

    try:
        for ch in chapters:
            ch_id = ch["id"]
            for lang in langs:
                offset = spec["book"]["pdf_offsets"][lang]
                out_dir = PROJECT_ROOT / "workspace" / "ocr" / lang / ch_id
                out_dir.mkdir(parents=True, exist_ok=True)
                fig_counter = 1
                for bp in range(ch["book_page_start"], ch["book_page_end"] + 1):
                    out_json = out_dir / f"p{bp:03d}.json"
                    if out_json.exists() and not args.force:
                        print(f"[SKIP] {out_json}")
                        continue
                    zh_png = PROJECT_ROOT / "workspace" / "rendered" / "zh" / ch_id / f"p{bp:03d}.png"
                    if lang == "en":
                        pdf_p = bp + offset
                        data = extract_en_page(en_pdf_handle.pages[pdf_p - 1], ch, bp, pdf_p, zh_png, fig_start_index=fig_counter)
                        fig_counter += len(data.get("figures", []))
                    else:
                        if not zh_png.exists():
                            raise FileNotFoundError(f"缺少渲染图，请先运行 02_render_pages.py: {zh_png}")
                        data = extract_zh_page(zh_png, ch, bp, bp + offset, fig_start_index=fig_counter)
                        fig_counter += len(data.get("figures", []))
                    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
                    print(f"[OK] {lang} {ch_id} p.{bp} -> {out_json} (blocks={len(data['blocks'])}, figures={len(data['figures'])})")
    finally:
        if en_pdf_handle:
            en_pdf_handle.close()


if __name__ == "__main__":
    main()
