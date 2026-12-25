# DeepSeek 任务 01：编写文本清洗校验与 Markdown 组装流水线脚本

请作为资深 Python + VitePress 工程师，帮我完成项目 `Grid-Systems-in-Graphic-Design` 的后半段流水线脚本：`pipeline/05_clean_and_build_md.py`。

## 背景与输入协议
项目根目录已有以下文件与约定：
1. `specs/chapters.json`：全书 29 章元信息（每章含 `id`, `group`, `title_zh`, `title_en`, `book_page_start`, `book_page_end`）。
2. `specs/glossary.json`：平面设计中英专业术语表（`terms: [{en, zh}]`）。
3. `workspace/ocr/{lang}/{chapter_id}/p{book_page:03d}.json`：由 Gemini 视觉解析产出的单页 JSON，结构遵循 `specs/schema.json`：
   - `lang`: `"zh"` 或 `"en"`
   - `chapter_id`: 如 `"11-margin-proportions"`
   - `book_page`: 印刷页码
   - `blocks`: 数组，元素 `type` 为 `heading | subheading | paragraph | list | quote | figure_ref`，段落可能带有 `continues_from_prev_page` / `continues_to_next_page`
   - `figures`: 数组，每项含 `id`（如 `fig-p040-01`）、`caption`、`kind`、`contains_language_text`（bool）
4. 已裁切好的图例位于：
   - 当 `contains_language_text == false`：`/images/figures/shared/{chapter_id}/{id}.webp`
   - 当 `contains_language_text == true`：`/images/figures/{lang}/{chapter_id}/{id}.webp`
5. 原书排版预览图位于：`/images/original-pages/{lang}/p{book_page:03d}.webp`

## 你需要编写的脚本功能（`pipeline/05_clean_and_build_md.py`）
请输出完整、可直接运行的 Python 3 脚本（仅使用标准库 + 可选 `openai` SDK 调用 DeepSeek API 做可选文本润色模式 `--use-deepseek`），要求实现：
1. **跨页段落自动拼接**：按 `book_page` 升序读取某章节所有 `p*.json`，若上一页末尾段落 `continues_to_next_page=true` 或下一页开头段落 `continues_from_prev_page=true`，自动无痕拼接（英文加空格并处理行尾连字符，中文直接拼接）。
2. **中英文标点与断行清洗**：修复中英文混排多余空格、误识全角/半角标点、残留连字符断词。
3. **术语一致性检查报告**：对照 `specs/glossary.json` 扫描章节文本，若发现疑似术语不一致或缺失图例文件（检查 `docs/public/...` 物理文件是否存在），在终端打印清晰的 Warning 清单。
4. **规范 VitePress Markdown 输出**：
   - 中文输出到 `docs/chapters/{chapter_id}.md`，英文输出到 `docs/en/chapters/{chapter_id}.md`。
   - 顶部写入标准 YAML frontmatter（`title`, `bookPages`）。
   - 每个 `figure_ref` 渲染为语义化 HTML（适配自定义样式）：
     ```html
     <figure class="book-figure">
       <img src="/images/figures/{bucket}/{chapter_id}/{fig_id}.webp" alt="{caption}" loading="lazy" />
       <figcaption>{caption}</figcaption>
     </figure>
     ```
     注意：VitePress 中 `public/` 下的图片路径在 HTML `<img>` 中需配合 `base` 或使用标准 Markdown 图片语法/相对路径确保在 `base: '/Grid-Systems-in-Graphic-Design/'` 下正常显示（请特别处理 `base` 路径兼容问题，例如在自定义组件或 Markdown 语法中正确引用）。
   - 章节末尾自动附加可选的原书排版预览组件：
     ```vue
     <OriginalPagePreview lang="zh" :pages="[
       { bookPage: 39, src: '/images/original-pages/zh/p039.webp' },
       ...
     ]" />
     ```
5. 支持命令行参数：`--chapter <id|all> --lang <zh|en|both> [--use-deepseek]`。

请直接给出完整代码以及测试运行命令。
