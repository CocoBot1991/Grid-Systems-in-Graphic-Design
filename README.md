# 平面设计中的网格系统 / Grid Systems in Graphic Design

📖 **在线阅读（VitePress 网页版）**：https://cocobot1991.github.io/Grid-Systems-in-Graphic-Design/

- **第 11 章样章（简体中文）**：https://cocobot1991.github.io/Grid-Systems-in-Graphic-Design/chapters/11-margin-proportions
- **Chapter 11 Sample (English)**：https://cocobot1991.github.io/Grid-Systems-in-Graphic-Design/en/chapters/11-margin-proportions

基于 **VitePress** 构建的《平面设计中的网格系统》（Josef Müller-Brockmann 著）中英双语网页阅读版。

## 特性
- **中英文独立切换**：右上角一键切换简体中文 / English，各章节一一对应。
- **高清图例与网格图示**：从原书高分辨率扫描页精准裁切并压缩为 WebP，保留图注与版式比例。
- **可选原书排版参考页**：章节底部支持折叠展开原书整页排版（可在 `docs/.vitepress/theme/featureFlags.ts` 中一键全局关闭）。
- **本地全文检索与暗黑模式**：基于 VitePress 内置本地索引与响应式三栏布局。

## 本地预览
```bash
npm install
npm run docs:dev
```

## 目录说明
- `docs/`：VitePress 站点源码、章节 Markdown 与压缩后的图例资源
- `pipeline/`：PDF 渲染、本地离线提取、图例裁切与 Markdown 组装脚本
- `specs/`：全书 29 章目录映射、JSON 数据协议与专业术语表
- `workspace/`：本地临时渲染页与中间 JSON（已加入 `.gitignore`，不提交到 Git）

## License
- 原书文字与图例版权归原作者及出版方（Arthur Niggli Ltd.）所有，本项目仅供个人学习与排版研究使用。
- 站点代码与构建脚本采用 MIT 协议开源。
