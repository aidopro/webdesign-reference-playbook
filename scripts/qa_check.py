#!/usr/bin/env python3
"""Static QA heuristics for a single HTML file. Standard library only.

Usage: python3 qa_check.py page.html [--json]
Exit code 1 if any FAIL. This inspects source only; it cannot see layout,
touch target size, jank or real performance. Test those in a browser.
"""
import json
import re
import sys
from html.parser import HTMLParser


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.viewport = False
        self.lang = False
        self.h1 = 0
        self.imgs = []
        self.links = []   # (tag, has_text_or_label)
        self.stack = []
        self.style = []
        self.in_style = False
        self.title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and a.get("lang"):
            self.lang = True
        if tag == "meta" and (a.get("name") or "").lower() == "viewport":
            self.viewport = True
        if tag == "h1":
            self.h1 += 1
        if tag == "img":
            self.imgs.append(a)
        if tag in ("a", "button"):
            label = bool(a.get("aria-label") or a.get("title"))
            self.stack.append([tag, label, False])
        if tag == "style":
            self.in_style = True
        if "style" in a and a["style"]:
            self.style.append(a["style"])

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if tag in ("a", "button") and self.stack:
            t, label, text = self.stack.pop()
            self.links.append((t, label or text))

    def handle_data(self, data):
        if self.in_style:
            self.style.append(data)
        if self.stack and data.strip():
            self.stack[-1][2] = True


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    src = open(path, encoding="utf-8", errors="replace").read()
    p = P()
    p.feed(src)
    css = "\n".join(p.style)
    low = src.lower()
    res = []

    def add(level, name, msg):
        res.append({"level": level, "check": name, "detail": msg})

    add("PASS" if p.viewport else "FAIL", "viewport meta", "present" if p.viewport else "missing <meta name=viewport>")
    add("PASS" if p.lang else "WARN", "html lang", "present" if p.lang else "missing lang attribute")
    add("PASS" if p.h1 == 1 else "WARN", "single h1", f"{p.h1} h1 found")

    no_alt = sum(1 for i in p.imgs if "alt" not in i)
    add("PASS" if no_alt == 0 else "FAIL", "img alt", f"{no_alt} of {len(p.imgs)} images lack alt")
    no_size = sum(1 for i in p.imgs if not (i.get("width") and i.get("height")))
    add("PASS" if no_size == 0 else "WARN", "img size attrs", f"{no_size} of {len(p.imgs)} images lack width/height (layout shift risk)")

    empty = sum(1 for _, ok in p.links if not ok)
    add("PASS" if empty == 0 else "FAIL", "empty links/buttons", f"{empty} without text or aria-label")

    has_motion = bool(re.search(r"@keyframes|animation\s*:|transition\s*:|gsap|framer-motion|requestAnimationFrame|three", css + low))
    has_rm = "prefers-reduced-motion" in low
    if has_motion:
        add("PASS" if has_rm else "FAIL", "reduced motion", "handled" if has_rm else "motion found but no prefers-reduced-motion rule")

    if ":hover" in css:
        guarded = "hover: hover" in css or "hover:hover" in css.replace(" ", "")
        add("PASS" if guarded else "WARN", "hover-only styles", "hover guarded by media query" if guarded else ":hover used without (hover: hover) guard, check touch fallback")

    wide = [m for m in re.findall(r"(?<![-\w])(?:min-)?width\s*:\s*(\d{3,4})px", css) if int(m) > 375]
    add("PASS" if not wide else "WARN", "fixed wide widths", f"{len(wide)} fixed px widths above 375 (check they sit inside media queries)" if wide else "none found")

    add("PASS" if "<title" in low else "WARN", "title tag", "present" if "<title" in low else "missing")
    add("PASS" if 'name="description"' in low.replace("'", '"') else "WARN", "meta description", "present" if 'name="description"' in low.replace("'", '"') else "missing")

    if "--json" in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        for r in res:
            print(f"[{r['level']}] {r['check']}: {r['detail']}")
        print("\nSource-level heuristics only. Verify 375/768/1280 px layout, touch targets and performance in a browser.")
    return 1 if any(r["level"] == "FAIL" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
