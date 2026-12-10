# Reference catalog (fetched 2026-12-10)

Status key: **verified** = stated on the fetched page. **unverified** = page returned too little, check by opening it.

## A. Design references (the guide's section 01)

| Site | URL | What it is | Use it for | Status |
|---|---|---|---|---|
| Supahero | https://supahero.io/ | Curated library of website hero sections, hundreds of entries by brand/studio, now folded into screensdesign. Has Tools, Templates, Pricing, Submit pages | comparing hero patterns across product, portfolio, agency sites | Listing and purpose verified. Per-hero visual traits (grid, type, color) were not in the fetched text: unverified |
| Codrops Webzibition | https://tympanus.net/codrops/webzibition/ | Exhibition-style archive of hand-picked websites, 2,080 entries at fetch time, mostly portfolio, studio, branding, tech | studying scroll, menu, page-transition behavior by opening entries | Purpose verified. Motion patterns are not described on the page: unverified, open entries to study |
| GDWEB | https://gdweb.co.kr/ | Korean web design gallery (good design web) | Korean typography, corporate and shop menu structures | Only meta tags came through and Korean text was garbled. Everything beyond the name is unverified |
| Refero | https://refero.design/ | UI/UX reference library for web and iOS, tens of thousands of screenshots, advanced search | sign-up, search, dashboard and other service flows | Purpose and search claim verified. Categories and filters unverified |

How to mine a gallery, since the pages themselves do not describe the visuals:

1. Pick 5 entries of the same type as the target page.
2. For each, note: hero structure, type scale (H1 size vs body), spacing rhythm, color count, motion on load and on scroll, CTA position.
3. Write the rule that repeats across at least 3 of the 5. Use the rule, not the pixels.

## B. Motion and code libraries (the guide's section 02)

| Site | URL | Stack and terms | Standout items named in the guide | Status |
|---|---|---|---|---|
| Codrops | https://tympanus.net/codrops/ | Tutorials and demos | Repetition Hover, Repeating Image Transition, Smooth Scrolling Image Effects, Inline Hover Reveals, Hover Motion Intro Animation | Demo list verified from guide links. License per demo: check each article |
| React Bits | https://reactbits.dev/ | Categories: Text Animations, Animations, Components, Backgrounds, Micro Interactions. JS or TS, plain CSS or Tailwind, copy source or CLI. Source on GitHub | Image Trail, Split Text, Blur Text, Click Spark, Aurora | Dependencies and license not on the page: check the GitHub repo |
| 21st.dev | https://21st.dev/ | Component marketplace and registry for React + Tailwind, shadcn registry format, "copy prompt" for agents, MCP and CLI. Free plan has daily copy limit, paid from about 6 USD per month billed yearly | 3D Marquee, Animated Marquee Hero, Text Marquee, Logo Cloud Marquee | Plan details verified. License text is on the Terms page, not fetched |
| Magic UI | https://magicui.design/ | 150+ animated components for landing pages. React, TypeScript, Tailwind, Motion. Free and open source, plus paid Magic UI Pro blocks | Animated Beam, Marquee, Magic Card, Blur Fade, Orbiting Circles | License type not stated on the page |
| Uiverse | https://uiverse.io/ | Community UI elements. Code as HTML/CSS, Tailwind, React, Figma. "Free for personal and commercial use". Categories: loaders, buttons, cards, styles, forms, tooltips and patterns | Buttons, Cards, Loaders collections | MIT not stated. Confirm per element if it matters |
| ThreeUI | https://threeui.com/ | three.js based catalog: sections, landing templates, buttons, text animation, 3D assets (GLB, PBR), pointer-reactive particle backgrounds, shader lighting, bloom post-processing. Some WebGPU. Pricing page exists | Backgrounds, Hero, Buttons, Interactive UI | Open source claim stated, license type and pricing not fetched |

## C. Effect picking by goal

| Goal | Good fits |
|---|---|
| Premium first impression | ThreeUI hero or Aurora background, Split Text or Blur Text headline |
| Trust and proof strip | Logo Cloud Marquee, Marquee |
| Feature explanation | Animated Beam, Magic Card, Orbiting Circles |
| Gallery or portfolio | Codrops image hover and scroll effects, Image Trail |
| Small delight | Click Spark, Uiverse buttons |
| Loading states | Uiverse loaders |
| Gentle section entrance | Blur Fade |

Rule of thumb: one signature effect per page, plus restrained entrances. Stacking five libraries produces a slow, noisy page.

## D. Other links in the guide

- Claude Code overview: https://code.claude.com/docs/en/overview
- Guide structure: 10 references, 3 workflow steps, 3 prompts, 4 FAQ answers (free or paid, HTML compatibility, link-only limits, mobile hover).
