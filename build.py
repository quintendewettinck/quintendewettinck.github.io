"""Build the website: insert the Markdown content into the static HTML.

Copies docs/ to _site/ and replaces each placeholder in index.html with the text of
content/<section>.md, so that the page can be read without JavaScript.
"""

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SITE = ROOT / "_site"


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def parse_markdown(html):
    # Convert headers
    html = re.sub(r"^### (.*$)", r"<h3>\1</h3>", html, flags=re.M)
    html = re.sub(r"^## (.*$)", r'<h2 class="title">\1</h2>', html, flags=re.M)
    html = re.sub(r"^# (.*$)", r'<h1 class="title">\1</h1>', html, flags=re.M)

    # Convert bold text
    html = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", html)

    # Convert italic text
    html = re.sub(r"\*(.*?)\*", r"<em>\1</em>", html)

    # Convert links
    html = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" class="cactus-link">\1</a>', html)

    # Convert unordered lists
    html = re.sub(r"^\s*- (.+)$", r"<li>\1</li>", html, flags=re.M)
    html = re.sub(r"(<li>.*</li>)", r"<ul>\1</ul>", html, count=1, flags=re.S)

    # Convert paragraphs (split by double newlines)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", html)]
    for i, p in enumerate(paragraphs):
        # Skip if empty or already wrapped in HTML tags
        if not p or (p.startswith("<") and p.endswith(">")):
            continue
        if any(tag in p for tag in ("<li>", "<h", "<ul>", "<div")):
            continue
        paragraphs[i] = f"<p>{p}</p>"
    html = "\n\n".join(paragraphs)

    # Clean up nested tags
    html = re.sub(r"<ul>\s*(<li>.*?</li>)\s*</ul>", r"<ul>\1</ul>", html, flags=re.S)
    html = html.replace("<li></li>", "")

    # Convert horizontal rules
    return re.sub(r"^---$", "<hr>", html, flags=re.M)


def render_section(match):
    markdown = (ROOT / "content" / f"{match[1]}.md").read_text(encoding="utf-8")
    return parse_markdown(strip_comments(markdown))


# Start from a clean copy of docs/
shutil.rmtree(SITE, ignore_errors=True)
shutil.copytree(ROOT / "docs", SITE)

# Remove comments first, so that commented-out sections (e.g. news) are not published
index = SITE / "index.html"
html = strip_comments(index.read_text(encoding="utf-8"))
html = re.sub(r'<div class="loading-spinner">Loading (\w+) content\.\.\.</div>', render_section, html)
index.write_text(html, encoding="utf-8")
