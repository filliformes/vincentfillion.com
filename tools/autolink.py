"""Turn every mention of a band, instrument or project into a link to its official place.

The names and their targets live in content.py (MENTIONS). This runs on each finished page:
it only touches visible text, never inside an existing link, a heading, the navigation,
a button, a script or an attribute. Each name is linked once per paragraph, and a page
never links to itself.
"""
import html
import re
from html.parser import HTMLParser

SKIP = {"a", "h1", "h2", "h3", "h4", "title", "script", "style", "button", "dt", "figcaption",
        "header", "nav", "footer", "label", "option", "textarea", "time"}
SKIP_CLASS = {"hud", "work-t", "work-m", "rel-t", "dots", "signal"}
BLOCK = {"p", "dd", "li", "div", "article", "section", "td", "h1", "h2", "h3", "h4", "figure"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def _pattern(names):
    alts = sorted(names, key=len, reverse=True)
    return re.compile(r"(?<![\w\[])(" + "|".join(re.escape(n) for n in alts) + r")(?![\w])")


class _Linker(HTMLParser):
    def __init__(self, table, here, row_ids):
        super().__init__(convert_charrefs=True)
        self.table, self.here, self.row_ids = table, here, row_ids
        self.rx = _pattern(table.keys())
        self.out, self.stack, self.done = [], [], set()
        self.skip_depth = 0
        self.article = None

    # ---- structure
    def handle_starttag(self, tag, attrs):
        self.out.append(self.get_starttag_text())
        if tag in VOID:
            return
        cls = set((dict(attrs).get("class") or "").split())
        skip = tag in SKIP or bool(cls & SKIP_CLASS)
        self.stack.append((tag, skip, self.article))
        if skip:
            self.skip_depth += 1
        if tag in BLOCK:
            self.done = set()
        if tag == "article":
            self.article = dict(attrs).get("id")

    def handle_startendtag(self, tag, attrs):
        self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        self.out.append(f"</{tag}>")
        # pop to the matching open tag (the site's HTML is well formed)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, skip, art in self.stack[i:]:
                    if skip:
                        self.skip_depth -= 1
                self.article = self.stack[i][2]
                del self.stack[i:]
                break

    def handle_comment(self, data):
        self.out.append(f"<!--{data}-->")

    def handle_decl(self, decl):
        self.out.append(f"<!{decl}>")

    def handle_pi(self, data):
        self.out.append(f"<?{data}>")

    # ---- text
    def handle_data(self, data):
        if self.stack and self.stack[-1][0] in ("script", "style"):
            self.out.append(data)
            return
        if self.skip_depth:
            self.out.append(html.escape(data, quote=False))
            return
        pos, parts = 0, []
        for m in self.rx.finditer(data):
            name = m.group(1)
            url = self.table[name]
            key = name
            if key in self.done or self._is_self(url):
                continue
            self.done.add(key)
            parts.append(html.escape(data[pos:m.start()], quote=False))
            parts.append(f'<a class="mention" href="{url}">{html.escape(name, quote=False)}</a>')
            pos = m.end()
        parts.append(html.escape(data[pos:], quote=False))
        self.out.append("".join(parts))

    def _is_self(self, url):
        if url == self.here:
            return True
        if "#" in url:
            page, anchor = url.split("#", 1)
            if page == self.here and anchor == self.article:
                return True
        return False


def autolink(page_html, table, here):
    """table: {visible name: href}; here: this page's file name (e.g. 'octocosme.html')."""
    p = _Linker(table, here, None)
    p.feed(page_html)
    p.close()
    return "".join(p.out)
