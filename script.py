import os
import datetime
from bs4 import BeautifulSoup
import html2text

# --- 配置区 (根据你的 Astro 需求调整) ---
CONFIG = {
    "input_dir": "./html_files",
    "output_dir": "./posts",
    "default_category": "General",
    "default_tags": ["Blog", "Imported"],
    "image_path": "./cover.webp",  # 默认封面
    "author": "LWR"
}


def setup_markdown_converter():
    h2t = html2text.HTML2Text()
    h2t.body_width = 0  # 禁用自动换行，保持原始段落结构
    h2t.ignore_links = False
    return h2t


def convert_html_to_astro_md():
    if not os.path.exists(CONFIG["output_dir"]):
        os.makedirs(CONFIG["output_dir"])

    h2t = setup_markdown_converter()
    today = datetime.datetime.now().strftime('%Y-%m-%d')
    #today = "2026-01-01"
    for filename in os.listdir(CONFIG["input_dir"]):
        if filename.endswith(".html"):
            file_path = os.path.join(CONFIG["input_dir"], filename)

            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')

                # 提取标题：优先取 h1, 其次 h2, 最后取文件名
                title_tag = soup.find(['h1', 'h2'])
                title = title_tag.get_text().strip() if title_tag else filename.replace('.html', '')

                # 尝试提取描述 (取第一个 p 标签的前 50 字)
                first_p = soup.find('p')
                description = first_p.get_text().strip()[:50] + "..." if first_p else "No description available."

                # 移除已提取的标题标签，避免在正文中重复
                if title_tag:
                    title_tag.decompose()

                # 转换正文
                markdown_body = h2t.handle(str(soup))

                # 构建 Astro 标准 Frontmatter
                frontmatter = (
                    f"---\n"
                    f"title: \"{title}\"\n"
                    f"published: {today}\n"
                    f"description: \"{description}\"\n"
                    f"image: \"{CONFIG['image_path']}\"\n"
                    f"tags: {CONFIG['default_tags']}\n"
                    f"category: \"{CONFIG['default_category']}\"\n"
                    f"author: \"{CONFIG['author']}\"\n"
                    f"draft: false\n"
                    f"---\n\n"
                    f"# {title}\n\n"
                    f"{markdown_body}"
                )

                new_filename = os.path.splitext(filename)[0] + '.md'
                with open(os.path.join(CONFIG["output_dir"], new_filename), 'w', encoding='utf-8') as f_out:
                    f_out.write(frontmatter)

                print(f"✅ 已转换: {filename} -> {new_filename}")


if __name__ == "__main__":
    convert_html_to_astro_md()
