"""MkDocs hooks：title=侧边栏短标题，page_title=正文长标题。"""

import re

_H1_RE = re.compile(r"^#\s+.+\n+", re.MULTILINE)


def on_page_markdown(markdown: str, page, config, files):
    page_title = (page.meta or {}).get("page_title")
    if not page_title:
        return markdown

    body = _H1_RE.sub("", markdown.lstrip(), count=1)
    return f"# {page_title}\n\n{body}"
