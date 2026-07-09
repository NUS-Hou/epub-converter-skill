---
name: "epub-pro-converter"
description: "EPUB 高清转换专家。将 EPUB 或 Apple Books 解包目录型 EPUB 转换为出版级 PDF 和结构化 Markdown；自动准备 Python 依赖、重打包目录型 EPUB、提取全文，适合需要阅读、检索、总结电子书全文时使用。"
---

# EPUB Pro Converter

本技能是专为“出版级高清转换”打造的技术工具箱。它专注于从 EPUB 到 PDF 和 Markdown 的高质量物理转换，确保电子书在不同设备上都能获得最佳的视觉呈现。

## 核心能力

1. **出版级 PDF 重构 (Technical)**：应用 13pt 字号、1.5em 行高、2.5cm 边距等行业最佳实践。自动提取并子集化嵌入 EPUB 内置矢量字体，确保跨设备高清呈现。
2. **结构化 MD 提取 (Technical)**：精准还原电子书层级、图片引用及脚注，生成适用于 Obsidian/Logseq 等笔记系统的 Markdown 源文件。
3. **极致容错与安全**：采用 MD5 文件名哈希与路径隔离技术，完美处理超长路径及特殊字符，确保转换过程 100% 成功。

## 闭环工作流

1. **[自动引导]**：优先运行 `script/run.py`，它会创建/复用 `work/epub-pro-converter-venv`，按 `script/requirements.txt` 安装依赖，并把 Apple Books 的目录型 `.epub` 自动重打包为标准 EPUB。
2. **[技术转换]**：包装器随后运行 `script/convert.py`。该阶段完成原始 EPUB 的解析、字体提取、PDF 渲染及 Markdown 同步。
3. **[质量自查]**：验证 PDF 页面完整性及 Markdown 图片引用的正确性。若目的是阅读/分析全文，优先使用生成的 `.md`。

## 目录结构

- `script/run.py`: 推荐入口。自动准备依赖，支持普通 EPUB 文件和解包目录型 EPUB。
- `script/convert.py`: 核心转换脚本。
- `script/requirements.txt`: Python 依赖清单。
- `reference/`: 出版排版规范 `typography_rules.md`。

## 使用方法

推荐入口：

```bash
python ~/.codex/skills/epub-pro-converter/script/run.py "path/to/book.epub"
```

Apple Books 中常见的“目录型 EPUB”也直接传目录路径：

```bash
python ~/.codex/skills/epub-pro-converter/script/run.py "path/to/Book.epub/"
```

如果依赖安装因网络/DNS 失败，按 Codex 沙箱规则用同一个命令请求联网授权后重试。依赖会安装到当前工作区的 `work/epub-pro-converter-venv`，不会污染系统 Python。

高级用法：如果依赖已准备好，也可以直接运行底层脚本：

```bash
work/epub-pro-converter-venv/bin/python ~/.codex/skills/epub-pro-converter/script/convert.py "path/to/book.epub"
```

## 适用场景

- 当用户要求“高质量”、“高清”、“专业排版”的 PDF 转换时。
- 当 EPUB 文件名包含特殊字符或路径极长时。
- 需要将电子书内容无损导入 Obsidian 等 Markdown 笔记工具时。
