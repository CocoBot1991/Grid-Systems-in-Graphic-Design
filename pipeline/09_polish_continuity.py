#!/usr/bin/env python3
"""
终审连贯性与小表格式化脚本：
1. 规范化第 7 章 p.18 的西塞罗/厘米度量换算表，并将其完整放进对应左文右图块中；
2. 规范化第 14 章页边距名称列表，合并孤立的「（left, right）」；
3. 自动无缝拼接全书 29 章中因跨栏轻微缩进误判导致的「句中硬断段」（保留短小标题与编号列表）；
4. 顺手修正扫描新发现的几处零星 OCR 错字（John Baskervile、右贞、13点钓行距、维特管威）。
"""
import glob
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

EXTRA_TYPOS = [
    ("John Baskervile", "John Baskerville"),
    ("右贞", "右页"),
    ("左贞", "左页"),
    ("13点钓行距", "13点的行距"),
    ("维特管威", "维特鲁威"),
]

P18_CONVERSION_LIST = """- **1 米** = 2660 点 = 221⅔ 西塞罗
- **1 法国尺** = 30 厘米 = 1 行数尺 = 798 点 = 66½ 西塞罗
- **1 毫米** = 2.66 点
- **1 点** = 0.376 毫米 = 1.07 英美点 = 0.0148 英尺
- **1 西塞罗** = 4.51 毫米"""


def fix_ch07_p18():
    p = PROJECT_ROOT / "docs" / "chapters" / "07-typographic-measuring-system.md"
    txt = p.read_text(encoding="utf-8")
    # 把被拆散在 <div class="book-spread"> 内外的 p.18 换算公式合并成规范列表并放入 .spread-text
    pat = re.compile(
        r"1米=2660点=221⅔西塞罗[^\n]*\n+\s*<div class=\"book-spread\">\s*\n<div class=\"spread-text\">\s*\n+=66½西塞罗[^\n]*",
        re.S,
    )
    if pat.search(txt):
        replacement = (
            '<div class="book-spread">\n'
            '<div class="spread-text">\n\n'
            + P18_CONVERSION_LIST
        )
        txt = pat.sub(replacement, txt)
        p.write_text(txt, encoding="utf-8")
        print("[FIX] 已规范化第 7 章 p.18 度量单位换算表")


def fix_ch14_margins():
    p = PROJECT_ROOT / "docs" / "chapters" / "14-construction-of-the-type-area.md"
    txt = p.read_text(encoding="utf-8")
    pat = re.compile(
        r"页边距的外缘=翻口或切口\s*\n+\s*（left,\s*right）\s*\n+\s*页边距的上缘=天头\s*\n+\s*页边距的下缘=地脚"
    )
    if pat.search(txt):
        rep = (
            "- **页边距的外缘** = 翻口或切口（left, right）\n"
            "- **页边距的上缘** = 天头\n"
            "- **页边距的下缘** = 地脚"
        )
        txt = pat.sub(rep, txt)
        # 若上面一行是「页边距的内缘=...」，也顺手统一为列表项
        txt = re.sub(r"(?m)^页边距的内缘\s*=\s*(.+)$", r"- **页边距的内缘** = \1", txt)
        p.write_text(txt, encoding="utf-8")
        print("[FIX] 已规范化第 14 章页边距名称列表")


def stitch_mid_sentence_breaks(text: str) -> tuple[str, int]:
    """合并明显在句子中间断开的相邻正文段（保留短标题、列表项、图注和组件标签）。"""
    parts = re.split(
        r"(^---[\s\S]*?---\s*|<script[\s\S]*?</script>|<figure[\s\S]*?</figure>|<OriginalPagePreview[\s\S]*?/>|</?div[^>]*>)",
        text,
    )
    total_stitched = 0
    for i in range(len(parts)):
        seg = parts[i]
        if not seg or seg.startswith("---") or seg.startswith("<"):
            continue
        paras = re.split(r"\n\n+", seg)
        merged = []
        for raw_p in paras:
            s = raw_p.strip()
            if not s:
                continue
            if (
                merged
                and not merged[-1].startswith(("#", "-", "|", ">"))
                and not s.startswith(("#", "-", "|", ">"))
                and len(merged[-1]) >= 22
                and re.search(r"[\u4e00-\u9fff，、—]$", merged[-1])
                and not re.match(r"^(图\s*\d+|第\s*\d+|步骤\s*\d+|[1-9]\.|[a-e]\.|开本[:：]|总页数[:：]|字体[:：])", s)
                and not re.search(r"^(?:[\u4e00-\u9fff]{2,10}[:：])", s)
            ):
                merged[-1] = merged[-1] + s
                total_stitched += 1
            else:
                merged.append(s)
        prefix = "\n\n" if seg.startswith("\n") else ""
        suffix = "\n\n" if seg.endswith("\n") else ""
        parts[i] = prefix + "\n\n".join(merged) + suffix

    out = "".join(parts)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out, total_stitched


def main():
    fix_ch07_p18()
    fix_ch14_margins()

    total_typos = 0
    total_stitched = 0
    for f in sorted(glob.glob(str(PROJECT_ROOT / "docs" / "chapters" / "*.md"))):
        p = Path(f)
        txt = p.read_text(encoding="utf-8")
        orig = txt
        for old, new in EXTRA_TYPOS:
            if old in txt:
                total_typos += txt.count(old)
                txt = txt.replace(old, new)
        txt, cnt = stitch_mid_sentence_breaks(txt)
        total_stitched += cnt
        if txt != orig:
            p.write_text(txt, encoding="utf-8")
    print(f"[DONE] 额外修正错别字 {total_typos} 处，无缝拼接句中误断段 {total_stitched} 处。")


if __name__ == "__main__":
    main()
