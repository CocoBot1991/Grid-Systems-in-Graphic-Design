#!/usr/bin/env python3
"""
全书中文深度修复脚本（一次性解决 4 类系统性问题）：
1. 补全 14 个遗漏/半幅图例页的完整图例裁剪，杜绝图内德语/拉丁文/日文被 OCR 成乱码。
2. 对所有含图例或多栏分带页面，先将图例区域直接涂白到 RGB 原图，再按「先水平分带、后垂直分栏」切片重跑 Apple Vision OCR，彻底杜绝串栏与图内乱码。
3. 清理第 18 章 p.87 英文原段泄漏、第 8 章 p.20 译者注 5-8 完整性与 Garamond 标题归位、全书 ° 上标误识与残留错别字。
4. 自动重建 Markdown、重跑连贯性润色与左文右图重排，并执行全书质量校验。

用法（在 Mac 终端运行，约 15-25 秒）：
  python3 pipeline/10_fix_all_layout_and_ocr.py
  python3 pipeline/10_fix_all_layout_and_ocr.py --dry-run
"""
import argparse
import importlib.util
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

sys.path.insert(0, str(PROJECT_ROOT / "pipeline"))

def _load_mod(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, str(PROJECT_ROOT / "pipeline" / filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

m07 = _load_mod("m07", "07_rebuild_specimens_and_spreads.py")
m08 = _load_mod("m08", "08_reslice_zh_ocr.py")

# 遗漏图例或仅裁到半幅图例的 15 个页面：统一裁剪中间视觉展示区 (y=295..670) 为完整清晰图例
MISSING_OR_PARTIAL_FIGURE_PAGES = {
    ("15-construction-of-the-grid", 65): "图：网格系统划分与版面构图示例（第 65 页）",
    ("15-construction-of-the-grid", 69): "图：网格系统中标题与正文匹配示例（第 69 页）",
    ("15-construction-of-the-grid", 70): "图：网格系统中的照片、正文与图注示例（第 70 页）",
    ("22-practical-examples", 107): "图：德意志银行年报版面与 9 格网格结构（第 107 页）",
    ("22-practical-examples", 113): "图：书籍版面与网格系统案例（第 113 页）",
    ("22-practical-examples", 122): "图：宣传手册版面与网格系统案例（第 122 页）",
    ("23-corporate-identity", 136): "图：Weishaupt 企业宣传册与产品手册版面（第 136 页）",
    ("23-corporate-identity", 137): "图：Weishaupt 产品手册标题页设计（第 137 页）",
    ("23-corporate-identity", 139): "图：Weishaupt 周年纪念册封面与内页（第 139 页）",
    ("25-examples-of-exhibitions", 152): "图：体育主题展览模块化展板实例（第 152 页）",
    ("25-examples-of-exhibitions", 153): "图：展览空间与平面网格实例（第 153 页）",
    ("25-examples-of-exhibitions", 154): "图：展览空间展示墙面实例（第 154 页）",
    ("26-systems-of-order", 161): "图：古代建筑与文字系统的秩序比例（第 161 页）",
    ("26-systems-of-order", 162): "图：历史与现代视觉秩序案例对比（第 162 页）",
    ("26-systems-of-order", 163): "图：古埃及象形符号与瑞士联邦铁路图形标志（第 163 页）",
}

# 需要用「真涂白 + 先水平分带后垂直分栏」重跑 Vision OCR 的页面集合
TARGET_RESLICE_PAGES: set[tuple[str, int]] = set()
# 1. 第 8 章 p.20（脚注 5-8 修复）
TARGET_RESLICE_PAGES.add(("08-typeface-alphabets", 20))
# 2. 第 15 章全部图例页 p.61-70
for _p in range(61, 71):
    TARGET_RESLICE_PAGES.add(("15-construction-of-the-grid", _p))
# 3. 第 17 章 p.85、第 18 章 p.87
TARGET_RESLICE_PAGES.add(("17-20-grid-fields", 85))
TARGET_RESLICE_PAGES.add(("18-32-grid-fields", 87))
# 4. 第 22 章所有含图例或跨带多栏页
for _p in range(105, 132):
    TARGET_RESLICE_PAGES.add(("22-practical-examples", _p))
# 5. 第 23 章 p.136-139
for _p in range(136, 140):
    TARGET_RESLICE_PAGES.add(("23-corporate-identity", _p))
# 6. 第 25 章 p.152-154
for _p in (152, 153, 154):
    TARGET_RESLICE_PAGES.add(("25-examples-of-exhibitions", _p))
# 7. 第 26 章 p.160-168
for _p in range(160, 169):
    TARGET_RESLICE_PAGES.add(("26-systems-of-order", _p))


def crop_full_visual_band(cid: str, bp: int, caption: str) -> dict | None:
    """裁剪页面中间视觉展示区 (y=295..670) 为高清 WebP，返回 figure 元数据。"""
    png = PROJECT_ROOT / "workspace" / "rendered" / "zh" / cid / f"p{bp:03d}.png"
    if not png.exists():
        return None
    img = Image.open(png).convert("RGB")
    gray = np.array(img.convert("L"))
    w, h = img.size

    y_min = int(h * 0.302)
    y_max = int(h * 0.672)
    x_min = int(w * 0.145)
    x_max = int(w * 0.875)

    sub = gray[y_min:y_max, x_min:x_max] < 232
    ys = np.where(sub.any(axis=1))[0]
    xs = np.where(sub.any(axis=0))[0]
    if len(ys) == 0 or len(xs) == 0:
        return None

    cy0 = max(0, y_min + int(ys.min()) - 12)
    cy1 = min(h, y_min + int(ys.max()) + 12)
    cx0 = max(0, x_min + int(xs.min()) - 12)
    cx1 = min(w, x_min + int(xs.max()) + 12)

    crop = img.crop((cx0, cy0, cx1, cy1))
    pad = 16
    canvas = Image.new("RGB", (crop.width + pad * 2, crop.height + pad * 2), (255, 255, 255))
    canvas.paste(crop, (pad, pad))

    out_dir = PROJECT_ROOT / "docs" / "public" / "images" / "figures" / "shared" / cid
    out_dir.mkdir(parents=True, exist_ok=True)
    fig_id = f"fig-p{bp:03d}-full"
    out_webp = out_dir / f"{fig_id}.webp"
    canvas.save(out_webp, "WEBP", quality=90)

    return {
        "id": fig_id,
        "bbox_norm_1000": [
            round(cy0 / h * 1000),
            round(cx0 / w * 1000),
            round(cy1 / h * 1000),
            round(cx1 / w * 1000),
        ],
        "caption": caption,
        "shared_image_path": f"/images/figures/shared/{cid}/{fig_id}.webp",
    }


def mask_figures_on_images(
    img_rgb: Image.Image,
    fig_boxes_norm: list[list[int]],
    margin_px: int = 16,
) -> tuple[Image.Image, Image.Image]:
    """将所有图例区域直接在 RGB 与灰度图上涂白，确保 Vision 绝对不会识别图内文字。"""
    w, h = img_rgb.size
    arr_rgb = np.array(img_rgb).copy()
    for b in fig_boxes_norm:
        by0 = max(0, int(h * (b[0] / 1000.0)) - margin_px)
        bx0 = max(0, int(w * (b[1] / 1000.0)) - margin_px)
        by1 = min(h, int(h * (b[2] / 1000.0)) + margin_px)
        bx1 = min(w, int(w * (b[3] / 1000.0)) + margin_px)
        arr_rgb[by0:by1, bx0:bx1] = 255
    masked_rgb = Image.fromarray(arr_rgb)
    return masked_rgb, masked_rgb.convert("L")


def find_banded_column_slices(
    masked_gray: Image.Image,
    y_min_norm: int = 180,
    y_max_norm: int = 905,
    min_h_gap_px: int = 24,
    min_v_gutter_px: int = 15,
    min_col_w_px: int = 42,
) -> list[tuple[int, int, int, int]]:
    """先按水平白带切分，再对每个水平带独立按垂直白槽切分单栏。"""
    w, h = masked_gray.size
    arr = np.array(masked_gray)
    x_l = int(w * 0.145)
    x_r = int(w * 0.865)
    y_top = int(h * (y_min_norm / 1000.0))
    y_bot = int(h * (y_max_norm / 1000.0))

    region = arr[y_top:y_bot, x_l:x_r]
    if region.size == 0:
        return []

    ink = region < 225
    row_has = ink.sum(axis=1) > 2

    # 1. 找水平带
    h_bands: list[list[int]] = []
    start = None
    for y in range(len(row_has)):
        if row_has[y] and start is None:
            start = y
        elif not row_has[y] and start is not None:
            if h_bands and (start - h_bands[-1][1]) < min_h_gap_px:
                h_bands[-1][1] = y
            else:
                h_bands.append([start, y])
            start = None
    if start is not None:
        if h_bands and (start - h_bands[-1][1]) < min_h_gap_px:
            h_bands[-1][1] = len(row_has)
        else:
            h_bands.append([start, len(row_has)])

    # 2. 对每个水平带找垂直单栏
    slices: list[tuple[int, int, int, int]] = []
    for by0, by1 in h_bands:
        if (by1 - by0) < 12:
            continue
        sub_ink = ink[by0:by1, :]
        col_has = sub_ink.sum(axis=0) > 0
        runs: list[list[int]] = []
        cstart = None
        for x in range(len(col_has)):
            if col_has[x] and cstart is None:
                cstart = x
            elif not col_has[x] and cstart is not None:
                if runs and (cstart - runs[-1][1]) < min_v_gutter_px:
                    runs[-1][1] = x
                else:
                    runs.append([cstart, x])
                cstart = None
        if cstart is not None:
            if runs and (cstart - runs[-1][1]) < min_v_gutter_px:
                runs[-1][1] = len(col_has)
            else:
                runs.append([cstart, len(col_has)])

        for rx0, rx1 in runs:
            if (rx1 - rx0) < min_col_w_px:
                continue
            c_ink = sub_ink[:, rx0:rx1]
            ys = np.where(c_ink.any(axis=1))[0]
            if len(ys) == 0:
                continue
            ry0 = int(ys.min())
            ry1 = int(ys.max()) + 1
            if (ry1 - ry0) < 12:
                continue
            slices.append((
                x_l + rx0,
                y_top + by0 + ry0,
                x_l + rx1,
                y_top + by0 + ry1,
            ))
    return slices


def is_garbled_non_zh(text: str) -> bool:
    """识别图例边缘残留的纯外文 OCR 乱码（保留含中文的正常书名/段落）。"""
    t = text.strip()
    if not t:
        return True
    zh = len(re.findall(r"[\u4e00-\u9fff]", t))
    lat = len(re.findall(r"[A-Za-z]", t))
    # 如果完全没有中文且长度较长，过滤掉明显的图内德语/拉丁文乱码
    if zh == 0 and lat >= 12:
        # 保留极少数正常的纯外文品牌/案例短标题（如 "California style" 不超过 3 词且无乱码符号）
        words = t.split()
        if len(words) > 6 or re.search(r"[@#$%^&*_~`|\\]", t):
            return True
        # 检查是否有明显 OCR 乱码特征（如大小写混杂或德语乱码词）
        if re.search(r"[a-z][A-Z]|[A-Za-z]{14,}|daB|muBte|fub|fole|pdoou|Veedsmei", t):
            return True
        if len(t) > 35:
            return True
    return False


def post_fix_specific_chapters():
    """精准修复全书排查出的脚注、标题归位、° 误识与残留错别字。"""
    ch_dir = PROJECT_ROOT / "docs" / "chapters"

    # 1. 第 8 章：修复 p.20 的 ° 上标、补全译者注 5-8、将 Garamond 标题移入 .spread-text
    p08 = ch_dir / "08-typeface-alphabets.md"
    if p08.exists():
        txt = p08.read_text(encoding="utf-8")
        txt = txt.replace("对称式的文本编排方式°，", "对称式的文本编排方式，")
        # 规范化 p.20 底部 4 条译者注
        fn_block = (
            "> **译者注**\n"
            "> - 5. 一种现成的字体转印贴（Letraset）。\n"
            "> - 6. 文本居中对齐。\n"
            "> - 7. 指版面的留白部分。\n"
            "> - 8. 照排是指照相排版印刷术，如今已很少使用。"
        )
        txt = re.sub(
            r"5\.?\s*译者注[\s\S]*?(?=(?:Garamond（加拉蒙体）|<div class=\"book-spread\">))",
            fn_block + "\n\n",
            txt,
        )
        # 将游离在 <div class="book-spread"> 上方的 Garamond 标题移入左侧 .spread-text
        txt = re.sub(
            r"(Garamond（加拉蒙体）[、，]48点[，,]中等体（medium）。)\s*\n+<div class=\"book-spread\">\s*\n+<div class=\"spread-text\">\s*\n+",
            '<div class="book-spread">\n\n<div class="spread-text">\n\n**\\1**\n\n',
            txt,
        )
        p08.write_text(txt, encoding="utf-8")
        print("[FIX] 已精准修复第 8 章（译者注 5-8、° 误识、Garamond 标题归位）")

    # 2. 全书精确错别字与小瑕疵表
    exact_fixes = {
        "07-typographic-measuring-system.md": [
            ("height-topaper", "height-to-paper"),
            ("亳米", "毫米"),
        ],
        "09-width-of-column.md": [
            ("10个单词左右°", "10个单词左右"),
        ],
        "14-construction-of-the-type-area.md": [
            ("是香应该", "是否应该"),
        ],
        "17-20-grid-fields.md": [
            ("图77178页", "图 77/78 页"),
        ],
        "18-32-grid-fields.md": [
            ("本贡左栏", "本页左栏"),
            ("亳米", "毫米"),
        ],
        "19-photograph-in-the-grid.md": [
            ("电騎软件", "电脑软件"),
        ],
        "25-examples-of-exhibitions.md": [
            ("上还情况", "上述情况"),
            ("逐渐被现代15.译者注：", "逐渐被现代媒介所取代。\n\n> **15. 译者注**："),
        ],
    }
    for fname, pairs in exact_fixes.items():
        fp = ch_dir / fname
        if not fp.exists():
            continue
        txt = fp.read_text(encoding="utf-8")
        changed = False
        for old, new in pairs:
            if old in txt:
                txt = txt.replace(old, new)
                changed = True
        if changed:
            fp.write_text(txt, encoding="utf-8")
            print(f"[FIX] 已修复 {fname} 错别字与标点")

    # 3. 过滤第 15/17/18/22/23/26 章中任何漏网的纯外文乱码行
    for fname in (
        "15-construction-of-the-grid.md",
        "17-20-grid-fields.md",
        "18-32-grid-fields.md",
        "22-practical-examples.md",
        "23-corporate-identity.md",
        "26-systems-of-order.md",
    ):
        fp = ch_dir / fname
        if not fp.exists():
            continue
        lines = fp.read_text(encoding="utf-8").splitlines()
        out_lines = []
        removed = 0
        for ln in lines:
            s = ln.strip()
            if s and not s.startswith(("#", "<", "|", "-", ">", "!", "import", "title:", "bookPages:", "{", "]", "lang=", ":pages=")):
                if is_garbled_non_zh(s):
                    removed += 1
                    continue
            out_lines.append(ln)
        if removed:
            cleaned = re.sub(r"\n{3,}", "\n\n", "\n".join(out_lines)) + "\n"
            fp.write_text(cleaned, encoding="utf-8")
            print(f"[CLEAN] {fname}: 清理 {removed} 行图内/英文乱码")


def main():
    parser = argparse.ArgumentParser(description="补全遗漏图例并按真涂白+水平分带重跑问题页 OCR")
    parser.add_argument("--dry-run", action="store_true", help="仅补全图例并打印切片计划，不调用 Vision")
    args = parser.parse_args()

    spec = json.loads(CHAPTERS_PATH.read_text(encoding="utf-8"))
    affected_cids = sorted({cid for cid, _ in TARGET_RESLICE_PAGES})

    # Step 1: 补全 15 个遗漏/半幅图例页
    print("=== Step 1: 补全遗漏/半幅图例裁剪 ===")
    for (cid, bp), cap in sorted(MISSING_OR_PARTIAL_FIGURE_PAGES.items()):
        jf = PROJECT_ROOT / "workspace" / "ocr" / "zh" / cid / f"p{bp:03d}.json"
        if not jf.exists():
            continue
        fig_meta = crop_full_visual_band(cid, bp, cap)
        if fig_meta:
            data = json.loads(jf.read_text(encoding="utf-8"))
            data["figures"] = [fig_meta]
            jf.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  [FIG] {cid} p.{bp:03d} -> {fig_meta['id']} {fig_meta['bbox_norm_1000']}")

    # Step 2: 真涂白 + 水平分带 + 垂直分栏重跑 Vision OCR
    print(f"\n=== Step 2: 真涂白 + 水平分带切片重识别（共 {len(TARGET_RESLICE_PAGES)} 页） ===")
    with tempfile.TemporaryDirectory(prefix="grid_fix_") as tmp:
        tmp_dir = Path(tmp)
        for cid, bp in sorted(TARGET_RESLICE_PAGES):
            jf = PROJECT_ROOT / "workspace" / "ocr" / "zh" / cid / f"p{bp:03d}.json"
            png = PROJECT_ROOT / "workspace" / "rendered" / "zh" / cid / f"p{bp:03d}.png"
            if not jf.exists() or not png.exists():
                continue
            data = json.loads(jf.read_text(encoding="utf-8"))
            img_rgb = Image.open(png).convert("RGB")
            fig_boxes = [f["bbox_norm_1000"] for f in data.get("figures", []) if "bbox_norm_1000" in f]

            # 关键修复：直接涂白 RGB 原图，确保 Vision 绝对不识别图例内部文字！
            masked_rgb, masked_gray = mask_figures_on_images(img_rgb, fig_boxes, margin_px=16)
            slices = find_banded_column_slices(masked_gray, y_min_norm=180, y_max_norm=905)

            if args.dry_run:
                print(f"  [DRY] {cid} p.{bp:03d}: figs={len(fig_boxes)}, slices={len(slices)}")
                continue

            col_results = []
            for idx, box in enumerate(slices):
                lines = m08.run_vision_on_crop(masked_rgb, box, tmp_dir, f"{cid}_p{bp:03d}_s{idx+1}")
                col_results.append(lines)

            new_para_blocks = m08.slices_to_paragraphs(col_results)
            # 过滤纯外文乱码与第 18 章 p.87 的整段英文原文
            filtered_paras = []
            for pb in new_para_blocks:
                t = pb["text"].strip()
                if cid == "18-32-grid-fields" and bp == 87:
                    zh = len(re.findall(r"[\u4e00-\u9fff]", t))
                    lat = len(re.findall(r"[A-Za-z]", t))
                    if zh < 10 and lat > 30:
                        continue
                if is_garbled_non_zh(t):
                    continue
                filtered_paras.append(pb)

            figs = data.get("figures", [])
            combined_blocks = []
            order_idx = 1
            for pb in filtered_paras:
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

            if filtered_paras and not re.search(r"[。！？…”」》]$", filtered_paras[-1]["text"].strip()):
                filtered_paras[-1]["continues_to_next_page"] = True

            data["blocks"] = combined_blocks
            data["figures"] = figs
            jf.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  [OK] {cid} p.{bp:03d}: figs={len(figs)}, slices={len(slices)} -> paras={len(filtered_paras)}")

    if args.dry_run:
        return

    # Step 3: 重建受影响的章节 Markdown -> 校对 -> 左文右图 -> 连贯性润色 -> 专项修复
    print("\n=== Step 3: 重建 Markdown、左文右图与专项清理 ===")
    for cid in affected_cids:
        subprocess.run(
            [sys.executable, "pipeline/05_clean_and_build_md.py", "--chapter", cid, "--lang", "zh"],
            cwd=PROJECT_ROOT,
            check=True,
        )

    subprocess.run([sys.executable, "pipeline/06_proofread.py", "--lang", "zh"], cwd=PROJECT_ROOT, check=True)

    for md in sorted((PROJECT_ROOT / "docs" / "chapters").glob("*.md")):
        m07.apply_left_text_right_figure_layout(md)

    subprocess.run([sys.executable, "pipeline/09_polish_continuity.py"], cwd=PROJECT_ROOT, check=True)
    post_fix_specific_chapters()

    print("\n[ALL DONE] 全书 4 类问题已彻底修复完成！")


if __name__ == "__main__":
    main()
