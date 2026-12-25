#!/usr/bin/env python3
"""
全书 OCR 错别字、图内乱码与格式自动校对脚本（支持 en / zh）。
对已生成的 docs/en/chapters/*.md 与 docs/chapters/*.md 进行系统性错字、
跨段断词、图内残余噪声、中圆点规范化和 Vue 模板安全符号修正。
"""
import argparse
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 英文原版 PDF 文本层高频 OCR 错字修正表
EN_EXACT_FIXES = [
    ("M6tteli", "Mötteli"),
    ("NeudG6rffer", "Neudörffer"),
    ("Neud6rffer", "Neudörffer"),
    ("K6in", "Köln"),
    ("G6ttingen", "Göttingen"),
    ("Ziirich", "Zürich"),
    ("Miinchen", "München"),
    ("Diisseldorf", "Düsseldorf"),
    ("Niirnberg", "Nürnberg"),
    ("i, ¢.", "i.e."),
    ("i, e.", "i.e."),
    ("e, g.", "e.g."),
    ("the grid {nto", "the grid into"),
    ("presen-\n\ntation", "presentation"),
    ("photo-\n\ntypesetting", "phototypesetting"),
    ("pro-\n\nportions", "proportions"),
    ("compara-\n\ntively", "comparatively"),
    ("deter-\n\nmines", "determines"),
    ("accommo-\n\ndated", "accommodated"),
    ("Fig. 2: er sich der Fille von jotwendig eine strenge", "Fig. 2: Illustration (p. 89)"),
]

# 英文图例内部残余德文乱码行 / 破坏 Vue 编译的花括号行清理
EN_NOISE_LINE_PATTERNS = [
    re.compile(r"^6nnen\.\s*Negativatzunge\|?$"),
    re.compile(r"^1aB es ein Nationaltheater$"),
    re.compile(r"^men dabeleinnal2u$"),
    re.compile(r"^'chlo rune$"),
    re.compile(r"^esprochen sokundbrr$"),
    re.compile(r"^roG0n beim\s*"),
    re.compile(r"^ynachte\. So ein gedankenie\}$"),
    re.compile(r"^in Gesellschalten oder Wo\}$"),
    re.compile(r"^unter don hier \{st mod schon$"),
    re.compile(r"^\{ersuchungon in don USA.*$"),
    re.compile(r"^\{chine$"),
    re.compile(r"^\{ieee ght$"),
    re.compile(r"^estaltung augonsehein\}ch$"),
    re.compile(r"^\{ode for Td$"),
    re.compile(r"^Ss >$"),
    re.compile(r"^——>$"),
]

# 中文扫描版 Apple Vision OCR 高置信错别字修正表
ZH_EXACT_FIXES = [
    # 实测全书高频形近错字
    ("视党", "视觉"),
    ("感党", "感觉"),
    ("无村线", "无衬线"),
    ("子号：", "字号："),
    ("贡面", "页面"),
    ("贡码", "页码"),
    ("贡边", "页边"),
    ("印剧", "印刷"),
    ("剧刷", "印刷"),
    ("插圈", "插图"),
    ("着作", "著作"),
    ("右側", "右侧"),
    ("左側", "左侧"),
    ("測量", "测量"),
    ("对兴", "对齐"),
    ("“•雅典", "“雅典"),
    ("版心寸", "版心尺寸"),
    ("页边矩", "页边距"),
    ("边矩", "边距"),
    ("行矩", "行距"),
    ("字矩", "字距"),
    ("栏矩", "栏距"),
    ("网洛", "网格"),
    ("字体排卬", "字体排印"),
    ("排卬", "排印"),
    ("视觉传迭", "视觉传达"),
    ("传迭", "传达"),
    ("比侧", "比例"),
    ("栏宽庋", "栏宽度"),
    ("行距庋", "行距"),
    ("标題", "标题"),
    ("插囯", "插图"),
    ("图倒", "图例"),
    ("图俐", "图例"),
    ("纸張", "纸张"),
    ("设汁", "设计"),
    ("设什", "设计"),
    ("建巩", "建筑"),
    ("可读住", "可读性"),
    ("易读住", "易读性"),
    ("统一住", "统一性"),
    ("秩序住", "秩序性"),
    ("客观住", "客观性"),
    ("清晰住", "清晰性"),
    ("视觉效杲", "视觉效果"),
    ("效杲", "效果"),
    ("结杲", "结果"),
    ("如杲", "如果"),
    ("园此", "因此"),
    ("园为", "因为"),
    ("园素", "因素"),
    ("巳经", "已经"),
    ("自已", "自己"),
    ("整休", "整体"),
    ("具休", "具体"),
    ("字休", "字体"),
    ("留曰", "留白"),
    ("空曰", "空白"),
    ("文宇", "文字"),
    ("数宇", "数字"),
    ("宇母", "字母"),
    ("段洛", "段落"),
    ("垂宜", "垂直"),
    ("对角绒", "对角线"),
    ("基绒", "基线"),
    ("网格绒", "网格线"),
    ("辅助绒", "辅助线"),
    ("轮廊", "轮廓"),
    ("构囯", "构图"),
    ("信患", "信息"),
    ("内谷", "内容"),
    ("主耍", "主要"),
    ("重耍", "重要"),
    ("需耍", "需要"),
    ("必耍", "必要"),
    ("一殷", "一般"),
    ("一玫", "一致"),
    ("不间", "不同"),
    ("相间", "相同"),
    ("空问", "空间"),
    ("时问", "时间"),
    ("之问", "之间"),
    ("中问", "中间"),
    ("问距", "间距"),
    ("问隔", "间隔"),
    ("容昜", "容易"),
    ("简単", "简单"),
    ("単元", "单元"),
    ("标淮", "标准"),
    ("淮确", "准确"),
    ("精淮", "精准"),
    ("规則", "规则"),
    ("原則", "原则"),
    ("實际", "实际"),
    ("這样", "这样"),
    ("這些", "这些"),
    ("這個", "这个"),
    ("這种", "这种"),
    ("這里", "这里"),
    # 剥离第 22 章《美术手帖》图内混入的日文残片前缀
    ("って。一见したどころ、混选というかフナ ー今ー的な収況を星しているんじゃないか日本艺术杂志", "日本艺术杂志"),
    ("いはお题痛から始まった。それが対必回系よ、語芸者だったら、聞いていろ人に何ら开本：", "开本："),
]

# 中文图例内部残余日文/符号噪声行清理
ZH_NOISE_LINE_PATTERNS = [
    re.compile(r"^するのは、国芸と紫术の違い.*$"),
    re.compile(r"^プクなものに預速するために.*$"),
    re.compile(r"^という気がするんです。$"),
    re.compile(r"^もいろいろ分かれていく.*$"),
    re.compile(r"^がいろいろ生まれると、.*$"),
    re.compile(r"^三令$"),
    re.compile(r"^C回メ$"),
    re.compile(r"^r9$"),
    re.compile(r"^←→$"),
    re.compile(r"^[AC你]$"),
]


def proofread_en_text(text: str) -> tuple[str, int]:
    changes = 0
    for old, new in EN_EXACT_FIXES:
        if old in text:
            cnt = text.count(old)
            text = text.replace(old, new)
            changes += cnt

    lines = text.splitlines()
    out_lines = []
    for line in lines:
        stripped = line.strip()
        matched_noise = False
        for pat in EN_NOISE_LINE_PATTERNS:
            if pat.search(stripped):
                if pat.pattern.startswith("^roG0n"):
                    line = pat.sub("", line)
                    changes += 1
                else:
                    matched_noise = True
                    changes += 1
                break
        if not matched_noise:
            out_lines.append(line)
    text = "\n".join(out_lines) + ("\n" if text.endswith("\n") else "")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text, changes


def proofread_zh_text(text: str) -> tuple[str, int]:
    changes = 0
    # 保护 frontmatter、script 和 OriginalPagePreview；允许对正文与 figure 图注执行高置信错字修正
    parts = re.split(r"(^---[\s\S]*?---\s*|<script[\s\S]*?</script>|<OriginalPagePreview[\s\S]*?/>)", text)
    for i in range(len(parts)):
        seg = parts[i]
        if not seg or seg.startswith("---") or seg.startswith("<script") or seg.startswith("<OriginalPagePreview"):
            continue
        for old, new in ZH_EXACT_FIXES:
            if old != new and old in seg:
                cnt = seg.count(old)
                seg = seg.replace(old, new)
                changes += cnt

        # 将日文片假名中点「・」及人名间的「•」统一为规范中文间隔号「·」
        if "・" in seg:
            changes += seg.count("・")
            seg = seg.replace("・", "·")
        new_seg = re.sub(r"([\u4e00-\u9fff])\s*•\s*([\u4e00-\u9fff])", r"\1·\2", seg)
        if new_seg != seg:
            changes += 1
            seg = new_seg

        # 清理中文标点前多余空格与半角混用
        new_seg = re.sub(r"([\u4e00-\u9fff])\s+([，。；：！？、）])", r"\1\2", seg)
        new_seg = re.sub(r"([\u4e00-\u9fff]),\s*([\u4e00-\u9fff])", r"\1，\2", new_seg)
        new_seg = re.sub(r"([\u4e00-\u9fff]);\s*([\u4e00-\u9fff])", r"\1；\2", new_seg)
        if new_seg != seg:
            changes += 1
            seg = new_seg

        # 清理图内残余日文/符号噪声行
        lines = seg.splitlines()
        out_lines = []
        for line in lines:
            stripped = line.strip()
            if any(pat.match(stripped) for pat in ZH_NOISE_LINE_PATTERNS):
                changes += 1
                continue
            out_lines.append(line)
        seg = "\n".join(out_lines) + ("\n" if seg.endswith("\n") else "")
        parts[i] = seg

    result = "".join(parts)
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result, changes


def run_lang(lang: str) -> None:
    folder = PROJECT_ROOT / "docs" / ("en/chapters" if lang == "en" else "chapters")
    files = sorted(folder.glob("*.md"))
    total_changes = 0
    modified_files = 0
    for f in files:
        orig = f.read_text(encoding="utf-8")
        fixed, cnt = proofread_en_text(orig) if lang == "en" else proofread_zh_text(orig)
        if cnt > 0 and fixed != orig:
            f.write_text(fixed, encoding="utf-8")
            total_changes += cnt
            modified_files += 1
            print(f"[FIX {lang}] {f.name}: {cnt} 处修正")
    print(f"[DONE {lang}] 共检查 {len(files)} 章，修正 {modified_files} 章，合计 {total_changes} 处。")


def main():
    parser = argparse.ArgumentParser(description="全书 OCR 错别字与格式校对")
    parser.add_argument("--lang", choices=["zh", "en", "both"], default="both")
    args = parser.parse_args()
    langs = ["zh", "en"] if args.lang == "both" else [args.lang]
    for lg in langs:
        run_lang(lg)


if __name__ == "__main__":
    main()
