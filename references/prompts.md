# Prompt templates

Based on the three prompts in the CORE CLASS guide, written out in full with fill-in brackets. Attach reference screenshots or source with each.

## 1. New homepage from references

```
Analyze the attached reference screenshots and URLs: [URL1], [URL2].
Do not copy images, text, logos or layouts. Write down the principles first:
layout grid, type scale, spacing rhythm, information hierarchy, motion style.

Then design a homepage for:
- Brand: [name]   Industry: [industry]   Target: [who]
- Goal: [inquiry / booking / purchase / sign-up]
- Stack: [plain HTML / Next.js / ...]
- Assets: [logo, photos, colors, fonts, copy]  (replace any reference assets with these)

Requirements:
- Mobile first, check 375 px, tablet, desktop
- Accessibility and readability: contrast, focus states, semantic headings, Korean line breaking (keep-all)
- One primary CTA per screen
- Copy must be specific and backed by facts I gave you. No filler superlatives.
Deliver: principle summary, section plan, then the code. List files created and how to run.
```

## 2. Add an animation to an existing site

```
Analyze this demo code: [demo URL or pasted source].
Apply it to: [section / selector] in my site.

First check and tell me, before editing:
1. Framework and dependency requirements and whether my stack supports them
2. License or terms of the demo
3. If incompatible, give an alternative

While applying:
- Match colors, fonts and images to my existing brand
- Keep every other feature working
- Support touch devices (provide a tap or scroll alternative to hover)
- Support prefers-reduced-motion with a static version
Report: files changed, how to run, test results, and what you could not test.
```

## 3. Final design and motion review

```
Review the page at [URL or path] at 375 px, 768 px and 1280 px.
Check: horizontal scroll, clipped text, touch target size (at least 44 px),
image weight, animation jank, keyboard access and focus order, reduced motion.
Fix only the problems. Keep existing design and features.
Report in two lists: "tested" (what you actually ran and saw) and "not verified".
```

## 4. Reference analysis (add-on, run before prompt 1)

```
Open these 5 pages: [urls]. For each, record hero structure, H1 vs body size,
spacing rhythm, number of colors, load and scroll motion, CTA position.
Output one table, then the 3 rules that repeat across at least 3 of the 5 pages.
Say which fields you could not observe.
```

## 5. Copy pass (run before delivery)

```
Extract all visible text from the page (headings, buttons, body, alt, meta description).
Apply the unslop rules in references/unslop-copy.md. Keep facts and product names.
Return a before/after table for every change and flag claims the client must verify.
```
