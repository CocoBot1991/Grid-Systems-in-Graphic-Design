#!/usr/bin/env python3
"""
按物理白缝分栏切片后再调用 Apple Vision OCR，彻底杜绝多栏（2/3/4 栏）横向串行问题。
支持全书 29 章中文一键重识别、自动连字拼接、p.17 活字点制表格规范化、错别字校对与左文右图重排。

用法（在 Mac 终端中运行）：
  python3 pipeline/08_reslice_zh_ocr.py
  python3 pipeline/08_reslice_zh_ocr.py --dry-run   # 仅检测分栏切片数量，不调用 Vision
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_PATH = PROJECT_ROOT / "specs" / "chapters.json"
VISION_BIN = PROJECT_ROOT / "workspace" / "vision_ocr_bin"

# 复用 07 脚本中的样张页定义
sys.path.insert(0, str(PROJECT_ROOT / "pipeline"))
import importlib.util

_spec07 = importlib.util.spec_from_file_location(
    "m07", str(PROJECT_ROOT / "pipeline" / "07_rebuild_specimens_and_spreads.py")
)
m07 = importlib.util.module_from_spec(_spec07)
_spec07.loader.exec_module(m07)

TEMPLATE_A_MAP = {
    (cid, bp): cap
    for cid, items in m07.TEMPLATE_A_PAGES.items()
    for bp, cap in items
}
TEMPLATE_B_MAP = {
    (cid, bp): cap
    for cid, items in m07.TEMPLATE_B_PAGES.items()
    for bp, cap in items
}

# p.17 英美点制旧名对照表（原书双栏小表，转成规范 Markdown 表格避免错行）
P17_POINT_TABLE = """| 点数 | 英美点制旧名 | 点数 | 英美点制旧名 |
| --- | --- | --- | --- |
| 6-point | nonpareil | 7-point | minion |
| 8-point | brevier | 9-point | bourgeois |
| 10-point | long primer | 12-point | pica |
| 14-point | english | 16-point | great primer（美国称 columbian） |
| 20-point | paragon | 24-point | two-line pica（double pica） |
| 28-point | double english | — | — |"""


def find_vertical_column_slices(
    img_gray: Image.Image,
    y_min_norm: int,
    y_max_norm: int,
    mask_boxes_norm: list[list[int]],
    min_gutter_px: int = 16,
    min_col_width_px: int = 45,
) -> list[tuple[int, int, int, int]]:
    """
    在给定纵向区域内屏蔽图例框后，按垂直纯白栏间距将文字区域切分为独立的单栏矩形 (x1, y1, x2, y2)。
    """
    w, h = img_gray.size
    arr = np.array(img_gray).copy()

    # 屏蔽左右页边距外的孤立页码
    x_left_bound = int(w * 0.145)
    x_right_bound = int(w * 0.865)
    y_top = int(h * (y_min_norm / 1000.0))
    y_bot = int(h * (y_max_norm / 1000.0))

    # 屏蔽所有已知图例框（含 10px 安全边距）
    for b in mask_boxes_norm:
        by0 = max(0, int(h * (b[0] / 1000.0)) - 10)
        bx0 = max(0, int(w * (b[1] / 1000.0)) - 10)
        by1 = min(h, int(h * (b[2] / 1000.0)) + 10)
        bx1 = min(w, int(w * (b[3] / 1000.0)) + 10)
        arr[by0:by1, bx0:bx1] = 255

    band = arr[y_top:y_bot, x_left_bound:x_right_bound]
    if band.size == 0:
        return []

    ink = band < 225
    col_proj = ink.sum(axis=0)
    has_ink = col_proj > 0

    # 找出所有连续墨迹区间，间隙 < min_gutter_px 视为同一栏内字距
    runs: list[list[int]] = []
    start = None
    for x in range(len(has_ink)):
        if has_ink[x] and start is None:
            start = x
        elif not has_ink[x] and start is not None:
            if runs and (start - runs[-1][1]) < min_gutter_px:
                runs[-1][1] = x
            else:
                runs.append([start, x])
            start = None
    if start is not None:
        if runs and (start - runs[-1][1]) < min_gutter_px:
            runs[-1][1] = len(has_ink)
        else:
            runs.append([start, len(has_ink)])

    slices = []
    for rx0, rx1 in runs:
        if (rx1 - rx0) < min_col_width_px:
            continue
        # 紧贴该栏上下墨迹边界
        sub_ink = ink[:, rx0:rx1]
        ys = np.where(sub_ink.any(axis=1))[0]
        if len(ys) == 0:
            continue
        ry0 = int(ys.min())
        ry1 = int(ys.max()) + 1
        if (ry1 - ry0) < 14:
            continue
        slices.append((
            x_left_bound + rx0,
            y_top + ry0,
            x_left_bound + rx1,
            y_top + ry1,
        ))
    return slices


def run_vision_on_crop(img_rgb: Image.Image, box: tuple[int, int, int, int], tmp_dir: Path, tag: str) -> list[dict]:
    """裁剪单栏并加 24px 白边后运行 Apple Vision OCR，返回按 y 排序的行列表。"""
    x1, y1, x2, y2 = box
    crop = img_rgb.crop((x1, y1, x2, y2))
    pad = 24
    canvas = Image.new("RGB", (crop.width + pad * 2, crop.height + pad * 2), (255, 255, 255))
    canvas.paste(crop, (pad, pad))
    tmp_png = tmp_dir / f"{tag}.png"
    canvas.save(tmp_png)

    res = subprocess.run([str(VISION_BIN), str(tmp_png), "zh"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Vision 识别失败 ({tag}): {res.stderr.strip()}")
    if not res.stdout.strip():
        return []
    lines = json.loads(res.stdout)
    lines.sort(key=lambda ln: (ln["bbox"][0], ln["bbox"][1]))
    return lines


def join_line_texts(lines_text: list[str]) -> str:
    """将单栏内多行文字无缝连接为自然段，自动修复行尾英文连字符断词。"""
    out = ""
    for raw in lines_text:
        t = raw.strip()
        if not t:
            continue
        if not out:
            out = t
            continue
        # 若上行以英文连字符结尾且下行以英文字母开头，无缝合并（如 Bask- + erville -> Baskerville）
        if out.endswith("-") and re.match(r"^[A-Za-z]", t):
            out = out[:-1] + t
        # 若上行末尾和下行开头都是英文字母/数字，中间加空格
        elif re.search(r"[A-Za-z0-9]$", out) and re.match(r"^[A-Za-z0-9]", t):
            out = out + " " + t
        else:
            out = out + t
    return out


def slices_to_paragraphs(col_ocr_results: list[list[dict]]) -> list[dict]:
    """将多个独立单栏的 OCR 结果按从左到右、从上到下合并为连贯段落。"""
    blocks: list[dict] = []

    for lines in col_ocr_results:
        # 过滤纯数字/纯符号噪点
        clean_lines = []
        for ln in lines:
            t = ln["text"].strip()
            if not t or re.fullmatch(r"[<>＜＞^vVK\d.,\s\-—]+", t):
                continue
            clean_lines.append(ln)
        if not clean_lines:
            continue

        col_left = min(l["bbox"][1] for l in clean_lines)
        heights = [max(10, l["bbox"][2] - l["bbox"][0]) for l in clean_lines]
        med_h = sorted(heights)[len(heights) // 2]
        # 栏宽约 1000（归一化到单栏本身），两字缩进约占单栏宽度的 9%~14%（即 >= 65 归一化单位）
        indent_thresh = 65

        cur_lines: list[str] = []
        prev_y1 = None
        for idx, ln in enumerate(clean_lines):
            txt = ln["text"].strip()
            y0, x0, y1, x1 = ln["bbox"]
            is_new_para = False
            if idx > 0:
                v_gap = y0 - prev_y1
                indented = (x0 - col_left) >= indent_thresh
                if v_gap > med_h * 0.9 or indented:
                    is_new_para = True
            if is_new_para and cur_lines:
                para_text = join_line_texts(cur_lines)
                blocks.append({"type": "paragraph", "text": para_text})
                cur_lines = [txt]
            else:
                cur_lines.append(txt)
            prev_y1 = y1

        if cur_lines:
            para_text = join_line_texts(cur_lines)
            # 若本栏首行没有缩进，且上一栏末段未以句末标点结尾，说明是跨栏续接句！
            first_indented = (clean_lines[0]["bbox"][1] - col_left) >= indent_thresh
            if blocks and blocks[-1]["type"] == "paragraph" and not first_indented:
                prev_txt = blocks[-1]["text"].rstrip()
                if not re.search(r"[。！？…”」》]$", prev_txt):
                    blocks[-1]["text"] = join_line_texts([prev_txt, para_text])
                    continue
            blocks.append({"type": "paragraph", "text": para_text})

    # 过滤掉极短的非中文碎片（如误识别的 1-2 字符）
    final_blocks = []
    for b in blocks:
        t = b["text"].strip()
        if not t:
            continue
        zh_cnt = len(re.findall(r"[\u4e00-\u9fff]", t))
        if zh_cnt == 0 and len(t) <= 6:
            continue
        final_blocks.append(b)
    return final_blocks


def fix_p17_markdown():
    """将第 7 章 p.17 错行的英美点制旧名双栏小表替换为规范 Markdown 表格。"""
    p = PROJECT_ROOT / "docs" / "chapters" / "07-typographic-measuring-system.md"
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    # 定位从 "在英美点制的字号中还保留了旧名" 到 "尽管铅字的高度" 之间的错行块
    pat = re.compile(
        r"(在英美点制的字号中还保留了旧名[：:;；])[\s\S]*?(尽管[铅字]?字的高度)"
    )
    if pat.search(txt):
        txt = pat.sub(r"在英美点制的字号中还保留了旧名：\n\n" + P17_POINT_TABLE + r"\n\n\2", txt)
        p.write_text(txt, encoding="utf-8")
        print("[FIX] 已规范化第 7 章 p.17 英美点制旧名对照表")


def main():
    parser = argparse.ArgumentParser(description="按物理白缝分栏切片重跑全书中文 OCR，彻底消除串栏")
    parser.add_argument("--chapter", default="all", help="章节 ID 或 all")
    parser.add_argument("--dry-run", action="store_true", help="仅检测分栏切片，不调用 Vision")
    args = parser.parse_args()

    spec = json.loads(CHAPTERS_PATH.read_text(encoding="utf-8"))
    chapters = spec["chapters"] if args.chapter == "all" else [c for c in spec["chapters"] if c["id"] == args.chapter]

    with tempfile.TemporaryDirectory(prefix="grid_cols_") as tmp:
        tmp_dir = Path(tmp)
        total_pages = 0
        multi_col_pages = 0

        for ch in chapters:
            cid = ch["id"]
            # 第 28、29 章是纯外文书目与艺术家索引，保持原样即可
            if cid in ("28-bibliography", "29-list-of-artists"):
                continue
            ocr_dir = PROJECT_ROOT / "workspace" / "ocr" / "zh" / cid
            ren_dir = PROJECT_ROOT / "workspace" / "rendered" / "zh" / cid

            for bp in range(ch["book_page_start"], ch["book_page_end"] + 1):
                jf = ocr_dir / f"p{bp:03d}.json"
                png = ren_dir / f"p{bp:03d}.png"
                if not jf.exists() or not png.exists():
                    continue
                total_pages += 1

                # Template B 全页样张无中文解说，直接跳过
                if (cid, bp) in TEMPLATE_B_MAP:
                    continue

                data = json.loads(jf.read_text(encoding="utf-8"))
                img_rgb = Image.open(png).convert("RGB")
                img_gray = img_rgb.convert("L")

                if (cid, bp) in TEMPLATE_A_MAP:
                    # 模板 A：只对底部中文解说区（y=705..900）进行物理白缝分栏切片！
                    slices = find_vertical_column_slices(img_gray, 705, 900, [], min_gutter_px=15)
                else:
                    # 普通图文页 / 纯文字页：屏蔽顶部眉题（y<180）与已知图例框后做垂直分栏切片
                    fig_boxes = [f["bbox_norm_1000"] for f in data.get("figures", []) if "bbox_norm_1000" in f]
                    slices = find_vertical_column_slices(img_gray, 180, 900, fig_boxes, min_gutter_px=16)

                if len(slices) >= 2:
                    multi_col_pages += 1

                if args.dry_run:
                    if len(slices) >= 2:
                        print(f"  [DRY] {cid} p.{bp}: {len(slices)} cols")
                    continue

                # 逐栏调用 Apple Vision OCR
                col_results = []
                for idx, box in enumerate(slices):
                    lines = run_vision_on_crop(img_rgb, box, tmp_dir, f"{cid}_p{bp:03d}_c{idx+1}")
                    col_results.append(lines)

                new_para_blocks = slices_to_paragraphs(col_results)

                # 保留原有的 figures（并在模板 A 中更新准确图注）
                figs = data.get("figures", [])
                if (cid, bp) in TEMPLATE_A_MAP and figs:
                    figs[0]["caption"] = TEMPLATE_A_MAP[(cid, bp)]

                # 组合 blocks：先文字后图（方便 07 脚本自动合成左文右图）
                combined_blocks = []
                order_idx = 1
                for pb in new_para_blocks:
                    pb["order"] = order_idx
                    order_idx += 1
                    combined_blocks.append(pb)
                for fg in figs:
                    combined_blocks.append({
                        "order": order_idx,
                        "type": "figure_ref",
                        "figure_id": fg["id"],
                    })
                    order_idx += 1

                if new_para_blocks:
                    if not re.search(r"[。！？…”」》]$", new_para_blocks[-1]["text"].strip()):
                        new_para_blocks[-1]["continues_to_next_page"] = True

                data["blocks"] = combined_blocks
                data["figures"] = figs
                jf.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
                print(f"[OK] {cid} p.{bp:03d}: {len(slices)} cols -> {len(new_para_blocks)} paras, {len(figs)} figs")

        print(f"\n[SUMMARY] 扫描 {total_pages} 页，其中多栏页 {multi_col_pages} 页。")

    if args.dry_run:
        return

    # 重建全部 29 章中文 Markdown -> 规范化 p.17 表格 -> 错别字校对 -> 套用左文右图
    print("\n>>> 重建全部 29 章中文 Markdown...")
    for ch in chapters:
        subprocess.run(
            [sys.executable, "pipeline/05_clean_and_build_md.py", "--chapter", ch["id"], "--lang", "zh"],
            cwd=PROJECT_ROOT,
            check=True,
        )

    fix_p17_markdown()

    print("\n>>> 运行全书中文错别字校对...")
    subprocess.run([sys.executable, "pipeline/06_proofread.py", "--lang", "zh"], cwd=PROJECT_ROOT, check=True)

    print("\n>>> 重新套用左文右图排版...")
    for md in sorted((PROJECT_ROOT / "docs" / "chapters").glob("*.md")):
        m07.apply_left_text_right_figure_layout(md)

    print("\n[ALL DONE] 全书分栏重识别、连贯性修复与左文右图排版全部完成！")


if __name__ == "__main__":
    main()
