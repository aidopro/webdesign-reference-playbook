#!/usr/bin/env python3
"""Build docs/index.html from docs/_template.html and the archive notes.

Parses the component tables in references/archive/react-bits.md and magic-ui.md
into JSON and injects them, so the site always matches the archive.
Usage: python3 scripts/build_site.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ARC = ROOT / "references" / "archive"


def rows(md, min_cols):
    out = []
    for line in md.splitlines():
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= min_cols and cells[0] not in ("Slug", "Group", "Dependency", "Component"):
            out.append(cells)
    return out


def react_bits():
    md = (ARC / "react-bits.md").read_text(encoding="utf-8")
    items = []
    section = None
    for block in re.split(r"\n## ", md):
        title = block.splitlines()[0]
        if title.startswith("Text animations"):
            section = "Text"
        elif title.startswith("Animations"):
            section = "Animation"
        elif title.startswith("Components"):
            section = "Component"
        elif title.startswith("Micro"):
            section = "Micro"
        elif title.startswith("Backgrounds"):
            section = "Background"
        else:
            continue
        if section == "Background":
            for g, slugs, mood in rows(block, 3):
                for s in re.split(r",\s*", slugs):
                    m = re.match(r"([a-z0-9-]+)(?:\(([^)]*)\))?", s.strip())
                    if not m:
                        continue
                    dep = m.group(2) or "-"
                    if dep in ("DOM", "이미지"):
                        dep = "-"
                    items.append(["React Bits", section, m.group(1), dep, "GL RM", f"{g} · {mood}", ""])
        elif section == "Micro":
            for slug, deps, note in rows(block, 3):
                items.append(["React Bits", section, slug, deps, "DOM RM", note, ""])
        else:
            for c in rows(block, 5):
                items.append(["React Bits", section, c[0], c[1], c[2], c[3], c[4]])
    return items


def magic_ui():
    md = (ARC / "magic-ui.md").read_text(encoding="utf-8")
    block = md.split("## Catalog", 1)[1].split("\n## ", 1)[0]
    items = []
    for c in rows(block, 5):
        group, slug, deps, tech, note = c[:5]
        group = {"Backgrounds": "Background", "Motion": "Animation", "Cards/Layout": "Component", "Buttons": "Button", "Visual": "Component", "Mockups": "Component"}.get(group, group)
        for s in slug.split(","):
            items.append(["Magic UI", group, s.strip(), deps, tech or "DOM", note, ""])
    return items


def main():
    data = react_bits() + magic_ui()
    tpl = (ROOT / "docs" / "_template.html").read_text(encoding="utf-8")
    html = tpl.replace("/*__DATA__*/[]", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    for key, name in (("B", "roastery-before"), ("A", "roastery-after")):
        src = (ROOT / "docs" / "samples" / f"{name}.html").read_text(encoding="utf-8")
        block = f'<script type="text/plain" id="src{key}">\n{src}</script>'
        html = html.replace(f"__SRC_{key}__", block)
    html = html.replace("__RB__", str(sum(1 for d in data if d[0] == "React Bits")))
    html = html.replace("__MU__", str(sum(1 for d in data if d[0] == "Magic UI")))
    (ROOT / "docs" / "index.html").write_text(html, encoding="utf-8")
    print(len(data), "components embedded")


if __name__ == "__main__":
    main()
