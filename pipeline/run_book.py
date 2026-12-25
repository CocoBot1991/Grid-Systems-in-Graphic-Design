#!/usr/bin/env python3
"""
一键调度整条流水线（默认免 API Key 本地离线模式，支持单章或全书 29 章）：
  02_render_pages.py -> 03_local_extract.py -> 04_crop_figures.py -> 05_clean_and_build_md.py

示例：
  python3 pipeline/run_book.py --chapter 11-margin-proportions --lang both
  python3 pipeline/run_book.py --chapter all --lang both
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHAPTERS_PATH = PROJECT_ROOT / "specs" / "chapters.json"


def run_step(cmd: list[str]) -> None:
    print(f"\n>>> {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=PROJECT_ROOT)
    if res.returncode != 0:
        raise SystemExit(f"步骤失败（退出码 {res.returncode}）：{' '.join(cmd)}")


def main():
    parser = argparse.ArgumentParser(description="一键执行 PDF -> 本地提取 -> 裁图 -> VitePress Markdown 流水线")
    parser.add_argument("--chapter", required=True, help="章节 ID（如 11-margin-proportions）或 all")
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    parser.add_argument("--use-gemini-api", action="store_true", help="改用 Gemini API（需设置 GEMINI_API_KEY）")
    parser.add_argument("--use-deepseek", action="store_true", help="启用 DeepSeek API 精修（需设置 DEEPSEEK_API_KEY）")
    parser.add_argument("--force", action="store_true", help="强制重跑提取")
    args = parser.parse_args()

    spec = json.loads(CHAPTERS_PATH.read_text(encoding="utf-8"))
    all_ids = [c["id"] for c in spec["chapters"]]
    target_ids = all_ids if args.chapter == "all" else [args.chapter]
    langs = ["zh", "en"] if args.lang == "both" else [args.lang]

    for ch_id in target_ids:
        if ch_id not in all_ids:
            raise SystemExit(f"未知章节 ID：{ch_id}")

        # 若当前章所需渲染图已全部存在，自动跳过 02_render_pages.py（无需本机安装 pypdfium2）
        ch_meta = next(c for c in spec["chapters"] if c["id"] == ch_id)
        render_lang = "both" if args.lang == "en" else args.lang
        need_langs = ["zh", "en"] if render_lang == "both" else [render_lang]
        all_rendered = all(
            (PROJECT_ROOT / "workspace" / "rendered" / lg / ch_id / f"p{bp:03d}.png").exists()
            for lg in need_langs
            for bp in range(ch_meta["book_page_start"], ch_meta["book_page_end"] + 1)
        )
        if all_rendered:
            print(f"[SKIP] {ch_id} 渲染图已就绪，跳过 02_render_pages.py")
        else:
            run_step([sys.executable, "pipeline/02_render_pages.py", "--chapter", ch_id, "--lang", render_lang])

        ocr_script = "pipeline/03_vision_ocr.py" if args.use_gemini_api else "pipeline/03_local_extract.py"
        ocr_cmd = [sys.executable, ocr_script, "--chapter", ch_id, "--lang", args.lang]
        if args.force:
            ocr_cmd.append("--force")
        run_step(ocr_cmd)

        for lang in langs:
            ocr_dir = PROJECT_ROOT / "workspace" / "ocr" / lang / ch_id
            if ocr_dir.is_dir():
                run_step([sys.executable, "pipeline/04_crop_figures.py", "--json", str(ocr_dir)])

        build_cmd = [sys.executable, "pipeline/05_clean_and_build_md.py", "--chapter", ch_id, "--lang", args.lang]
        if args.use_deepseek:
            build_cmd.append("--use-deepseek")
        run_step(build_cmd)

    print("\n[ALL DONE] 流水线执行完成！")


if __name__ == "__main__":
    main()
