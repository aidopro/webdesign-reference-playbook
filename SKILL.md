---
name: webdesign-reference-playbook
description: Plan, build and QA a website using curated design and motion references (Supahero, Codrops, GDWEB, Refero, React Bits, 21st.dev, Magic UI, Uiverse, ThreeUI), with a skill-discovery step up front and an unslop pass on all copy. Use for "홈페이지 만들어줘", "웹페이지 디자인", "랜딩페이지", "애니메이션 추가", "레퍼런스 참고해서", "디자인 검수", web design, hero section, motion effects, or reviewing a page on mobile.
---

# Web Design Reference Playbook

Distilled from the CORE CLASS guide "감각적인 웹사이트를 만드는 레퍼런스 10곳" and the sites it links to. The method: pick a reference, extract principles instead of pixels, pick an effect only after checking its code and license, apply it, then verify on real viewports and report what was and was not tested.

## Hard rules

1. Never copy another brand's images, copy, logo or layout wholesale. Extract principles (hierarchy, spacing, rhythm, motion timing), then rebuild with the user's own brand assets.
2. Check framework, dependencies and license of any effect before using it. If incompatible, propose an alternative before writing code.
3. Mobile first. Hover is never the only way to reach content.
4. Respect `prefers-reduced-motion`.
5. Report tested and untested items separately. Do not claim a result that was not run.
6. Pages must pass the unslop step (section 8) before delivery.
7. No design work before the reference log (section 2) is filled. Passing `qa_check.py` and `slop_scan.py` proves a page is clean, not that it has a design direction. If the archive has nothing for this page type and the galleries could not be opened, say so in the report instead of skipping silently.

## 0. Discover existing skills first (find-skills)

Before building, check whether a better-fitting skill already exists. Do not recommend anything on search results alone.

```bash
npx skills find "<keywords>"      # e.g. "web design", "landing page", "tailwind", "accessibility"
npx skills add <owner/repo@skill> -g -y   # only after the user agrees
```

Quality gate before recommending: install count (prefer 1K+, be wary under 100), source reputation (official orgs first), repo stars (under 100 means skepticism). Known strong sources named by the find-skills skill: `vercel-labs/agent-skills` and `anthropics/skills` (frontend-design).

Run searches for the project's actual need (stack, page type, a11y, SEO). If nothing relevant is found, say so and continue with this playbook. Also check locally installed skills (for example `frontend-design`) and use them alongside this one.

## 1. Intake (ask only what is missing)

| Item | Why it matters |
|---|---|
| Brand name, industry, target customer | decides tone and reference type |
| Page goal (inquiry, booking, purchase, sign-up) | decides hero CTA and section order |
| Stack (plain HTML, Next.js, Vite, WordPress...) | decides which effects are usable |
| Assets on hand (logo, photos, copy, colors, fonts) | prevents placeholder-looking output |
| Existing site or screenshots | modify in place, keep working features |
| Languages (Korean only, KR+EN, JP) | font stack, line breaking, copy length |

## 2. Pick references by need

| Need | Go to | What to take |
|---|---|---|
| First-screen composition | Supahero | how title, image, button and whitespace combine in hero sections |
| Whole-experience feel (scroll, menu, transitions) | Codrops Webzibition | curated showcase of strong sites, study the interaction patterns by opening them |
| Korean typography, menu structure, corporate and shop sites | GDWEB | Korean-market patterns |
| Service flows (sign-up, search, dashboard) | Refero | screenshot library with search, for app-style screens |
| Effects and code | Codrops, React Bits, 21st.dev, Magic UI, Uiverse, ThreeUI | see `references/sites.md` |

**Archive first, never reopen the sites.** The sites were analyzed once and the findings are stored in `references/archive/` (start with its `README.md`). Use those notes as the source of truth. Reopen a site only if the user asks for a refresh or a needed fact is marked `UNKNOWN` and matters for the task; then update the archive and its snapshot date. Notes older than 90 days may be stale for counts, plans and component lists.

- `archive/design-galleries.md`: Supahero hero archetypes A–G, Webzibition trends, GDWEB taxonomy and jury criteria, Refero flow checklists
- `archive/react-bits.md`: all 221 React Bits components (deps, tech, key props, license)
- `archive/magic-ui.md`: all 78 Magic UI components (deps, props, landing recipe, license)
- `archive/other-libraries.md`: 21st.dev terms, Uiverse, ThreeUI plans
- `archive/codrops-effects.md`: effect ideas in neutral terms, with a licensing warning
- `archive/pick-by-goal.md`: goal to reference and effect, plus a license quick map
- `archive/review-rubric.md`: 100-point self-review based on Korean award jury criteria; report the score

`references/sites.md` keeps the short catalog and URLs.

### Reference log (required before any layout or styling)

Fill this from the stored archive (`references/archive/`), not by reopening the sites. Entry names and hero archetypes recorded there count as evidence. Reopen a gallery only for a refresh the user asked for, or when the archive has nothing for this page type; in that case view 5+ entries, then add what you learned to the archive.

```
Page type:        e.g. small studio landing, product hero, booking flow
Entries viewed:   5+ names with the gallery they came from
Repeated rules:   only rules seen in 3+ entries, each with the entries that show it
Applied as:       rule -> what it became on this page
Not used:         rules seen but rejected, and why (assets missing, wrong tone, too heavy)
```

Example (pilates sample in `docs/samples/studio-after.html`): 14 Supahero heroes plus Fitlab from Codrops Webzibition gave "oversized type owns the first screen", "line art instead of stock photo", "one loud accent", "pill nav", "live info card in a hero corner".

## 3. Choose an effect (STEP 02 protocol)

For every effect, fill this before coding:

```
Effect:           name + URL
Needs:            React? Tailwind? GSAP? three.js? Motion?
License / terms:  checked where? (GitHub repo, Terms page)
Fits our stack:   yes / needs conversion / no -> alternative
Mobile behavior:  touch fallback defined?
Reduced motion:   static fallback defined?
Performance cost: images, canvas/WebGL, scroll listeners
```

Stack compatibility cheat sheet:

| Source | Typical form | Plain HTML | React/Next | Notes |
|---|---|---|---|---|
| Uiverse | HTML/CSS (also Tailwind, React) | direct | convert to JSX | state of license: "free for personal and commercial use" on the site, confirm per item |
| React Bits | JS/TS x CSS/Tailwind, copy or CLI | needs port | direct | check GitHub repo for license and deps |
| Magic UI | React + TypeScript + Tailwind + Motion | no | direct | free open source, Pro blocks are paid |
| 21st.dev | shadcn registry, copy prompt, MCP | no | direct | free plan limits copies per day, check Terms |
| ThreeUI | three.js, WebGL, GSAP/Lenis style scroll | possible | possible | heavy, test mobile GPU and battery |
| Codrops demos | vanilla JS or GSAP tutorials | direct | adapt | read the article's license note |

## 4. Build rules

- Layout: one clear focal point per screen, 8-pt spacing scale, max 2 typefaces, a type scale with a visible jump between H1 and body.
- Hero: one promise, one primary CTA, proof within the first scroll (number, logo row, short testimonial).
- Korean: set `word-break: keep-all`, `line-height` 1.6-1.8 for body, avoid very light weights on small sizes.
- Motion: durations 150-400 ms for UI, 600-1200 ms for entrances, ease-out for entering, never block content behind an animation.
- Images: set width and height, lazy-load below the fold, modern formats, no unoptimized hero over about 300 KB where avoidable.
- Accessibility: contrast, visible focus, semantic landmarks, one H1, alt text, keyboard reachable menus.
- Keep existing features working when adding motion. Change only what was asked.

Reusable motion snippets (touch fallback, reduced motion, scroll reveal) are in `references/motion-recipes.md`.

## 5. Prompt templates

Three ready-to-paste prompts (new homepage, add animation to existing site, final design and motion review) are in `references/prompts.md`. Fill the brackets, attach screenshots or source, then run.

## 6. QA

Run the static checker, then verify in a browser at 375 px, 768 px and 1280 px.

```bash
python3 scripts/qa_check.py path/to/index.html
```

It flags: missing viewport meta, missing `lang`, images without alt or size, hover-only styles, animation without `prefers-reduced-motion`, fixed pixel widths wider than a phone, multiple or missing H1, empty links and buttons. It is a heuristic pass on source. It cannot see layout, touch target size, jank or real performance, so those stay in the manual checklist in `references/qa-checklist.md` and must be reported as tested or untested.

## 7. Report format

```
Rubric score:    xx/100 from archive/review-rubric.md, one line of evidence per area
References:      entries viewed, repeated rules, how each was applied (from the reference log)
Changed files:   list
How to run:      command or "open index.html"
Tested:          what was actually run, on which viewport
Not tested:      what was not run, and why
Open risks:      license to confirm, assets needed, perf concerns
```

## 8. Unslop pass (all visible copy)

Run on headlines, CTAs, section copy, meta description and alt text before delivery. Full rules and Korean patterns: `references/unslop-copy.md`. Quick scan:

```bash
python3 scripts/slop_scan.py path/to/index.html
```

If the full unslop skill is installed (`npx skills add https://github.com/cursor/plugins --skill unslop`), invoke it on the extracted copy as well. Keep facts, product names and the brand's real voice. Replace vague superlatives with specifics the client can actually back up.

## Source and attribution

Method and reference list adapted from CORE CLASS (instagram.com/coreclass.kr) "감각적인 웹사이트를 만드는 레퍼런스 10곳". Site descriptions in `references/sites.md` come from fetched pages on 2026-12-10, with gaps stated.
