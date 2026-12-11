#!/usr/bin/env python3
"""Scan visible copy for common AI/marketing slop. Standard library only.

Usage: python3 slop_scan.py page.html|text.txt
The pattern list is a heuristic starter set, not a detector of authorship.
Always read flagged lines in context before changing them.
"""
import re
import sys
from html.parser import HTMLParser

EN = [
    r"in today'?s (fast[- ]paced|digital|ever[- ]changing)", r"let'?s dive in", r"here'?s the thing",
    r"\bseamless(ly)?\b", r"cutting[- ]edge", r"game[- ]chang", r"\brobust\b", r"\bunlock\b",
    r"\belevate\b", r"\bleverage\b", r"transform your", r"take (it|your \w+) to the next level",
    r"not just .{1,40}, but", r"ready to take the next step",
]
KO = [
    "혁신적인", "차별화된", "최상의", "최고의 서비스", "압도적인", "프리미엄 서비스", "원스톱",
    "새로운 기준", "를 넘어", "단순한", "고객 감동", "한 차원 높은", "지금 바로 경험", "놓치지 마세요",
    "새로운 가능성", "최적의 솔루션",
]


class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        a = dict(attrs)
        for k in ("alt", "title", "aria-label", "content"):
            if a.get(k) and (k != "content" or (a.get("name") or "").lower() in ("description",)):
                self.out.append(a[k])

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, d):
        if not self.skip and d.strip():
            self.out.append(d.strip())


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    if sys.argv[1].lower().endswith((".html", ".htm")):
        t = T()
        t.feed(raw)
        lines = t.out
    else:
        lines = [l for l in raw.splitlines() if l.strip()]

    hits = 0
    for i, line in enumerate(lines, 1):
        found = []
        for pat in EN:
            if re.search(pat, line, re.I):
                found.append(pat)
        for w in KO:
            if w in line:
                found.append(w)
        if "—" in line:
            found.append("em dash")
        if re.search(r"[\U0001F300-\U0001FAFF]", line):
            found.append("emoji")
        if found:
            hits += 1
            print(f"#{i}: {line[:110]}\n     flags: {', '.join(found)}")
    print(f"\n{hits} flagged of {len(lines)} text lines. Rewrite with specifics, keep facts and names.")
    return 0


if __name__ == "__main__":
    # Windows consoles (cp949 etc.) cannot print emoji; never crash mid-report.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
