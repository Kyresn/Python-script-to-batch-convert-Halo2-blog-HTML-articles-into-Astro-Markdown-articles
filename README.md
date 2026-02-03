# Halo2 博客 HTML文章 批量转 Astro Markdown 文章Python脚本分享

[**📝 我的网站**](https://www.kyresn114.top/)

如果你正准备从 Halo2 迁移到 Astro 框架（例如Fuwari博客），或者手中有一堆 HTML 格式的文章需要处理，手动转换 MarkDown并添加Frontmatter 简直是噩梦。

我用 Gemini 编写并优化了一个 **Python 通用转换脚本**。它能自动提取标题、生成描述、配置 Astro 标准的 Frontmatter 字段，并完成 HTML 到 Markdown 的转换。

------

## ✨ 脚本核心功能

- **智能标题识别**：优先提取 HTML 内部的 `<h1>` 或 `<h2>` 标签，若无则自动 fallback 到文件名。
- **Frontmatter 自动生成**：自动填充 `title`, `published`, `description`, `tags`, `category` 等 Astro 常用字段。
- **描述自动截取**：自动抓取正文第一个段落的前 50 个字作为文章摘要（description）。
- **正文清理**：转换时自动移除原有的 HTML 标题标签，避免 Markdown 中出现双重标题。
- **灵活配置**：通过顶部 `CONFIG` 字典一键修改全局参数。

------

## 🛠️ 环境准备

你需要安装以下 Python 库：

Bash

```cmd
pip install beautifulsoup4 html2text
```



------

## 📝 使用建议

1. **文件存放**：在脚本同级目录下新建 `html_files` 文件夹，把 `.html` 文件丢进去即可。

2. **图片处理**：HTML 中的图片链接会保留。如果你的图片是本地路径，转换后可能需要手动批量替换 Markdown 中的图片前缀，或将图片移动到 Astro 的 `public` 目录下。

3. **日期提取**：目前的日期默认为“当前时间”。可以通过修改如下字段

   ```python
   # 默认发布日期设为当前日期，你也可以手动修改
   #    today = datetime.datetime.now().strftime('%Y-%m-%d')   修改前
        today = "2026-01-01"                                   #修改后
   ```

   
