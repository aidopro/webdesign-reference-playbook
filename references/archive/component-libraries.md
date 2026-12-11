# Component and effect libraries (snapshot 2026-12-12)

Pages were mostly script-rendered, so source tabs and some details were not visible. Gaps are marked UNKNOWN. Parameter tables are facts about APIs, not source code.

## React Bits  https://reactbits.dev/
- Scale STATED (GitHub): Text Animations 33, Animations 38, Components 48, Micro 34, Backgrounds 63. About 50k stars.
- License STATED: "MIT + Commons Clause", described as free for personal and commercial use. Commons Clause normally forbids selling the software itself. Using components inside a client website is the intended use; reselling the components as a product is not. Read LICENSE.md before anything unusual.
- Install STATED, four variants (language JS or TS, styling CSS or Tailwind; suffix shows it: `TS-TW`):
  - `npx shadcn@latest add @react-bits/<Name>-<VARIANT>` (example `SplitText-TS-TW`)
  - `npx jsrepo@latest add https://reactbits.dev/r/<Name>-<VARIANT>`
  - manual copy from the Code tab, then install the listed dependencies yourself
- Named components from the guide:
  - Split Text: splits text into characters or words and staggers their entrance
  - Blur Text: text starts blurred and sharpens in
  - Image Trail: cursor-following image trail with several built-in variants
  - Click Spark: spark burst on each click; shapes dash, comet, dot, star
  - Aurora: soft aurora background that drifts toward the cursor
- UNKNOWN: per-component dependencies (likely animation or WebGL libraries, confirm in the Code tab), props and defaults, touch behavior.

## Magic UI  https://magicui.design/
- What STATED: UI library for design engineers, 150+ animated components, aimed at landing pages. React, TypeScript, Tailwind CSS, Motion. Free and open source; Magic UI Pro is a paid set of 50+ blocks and templates. License type: UNKNOWN (not stated on the pages read).
- Install STATED: `pnpm dlx shadcn@latest add @magicui/<component>` (npm, yarn, bun tabs exist). Docs show two import paths (`@/components/ui/...` and `@/registry/magicui/...`); check the path the CLI actually generated.

| Component | Key props (default) | Notes |
|---|---|---|
| Marquee | reverse (false), pauseOnHover (false), vertical (false), repeat (4), className | speed via CSS variable `--duration` (example 20s); no reduced-motion handling documented, add your own |
| Blur Fade | duration (0.4), delay (0), offset (6), direction ("down"), inView (false), inViewMargin ("-50px"), blur ("6px"), variant | demos stagger delay as 0.25 + index * 0.05 |
| Magic Card | mode ("gradient" or "orb"), gradientSize (200), gradientColor (#262626), gradientOpacity (0.8), gradientFrom (#9E7AFF), gradientTo (#FE8BBB); orb mode adds glowFrom, glowTo, glowAngle (90), glowSize (420), glowBlur (60), glowOpacity (0.9) | cursor-following spotlight and border highlight; hover based, give touch a static look |
| Animated Beam | containerRef, fromRef, toRef, curvature (0), reverse (false), duration (5), delay (0), repeat (Infinity), pathColor (gray), pathWidth (2), pathOpacity (0.2), gradientStartColor (#ffaa40), gradientStopColor (#9c40ff), start/end X and Y offsets (0) | ref based: a relative container, forwardRef nodes, one beam per pair |
| Orbiting Circles | reverse (false), duration (20), delay (10), radius (160), path (true), iconSize (30), speed (1) | parent needs relative position, fixed height, overflow hidden; inner orbit uses smaller radius plus reverse |

- Typical use: logo strip (Marquee), section entrance (Blur Fade), feature card hover (Magic Card), integration diagram (Animated Beam), tech-stack hero (Orbiting Circles).

## 21st.dev  https://21st.dev/
- What STATED: marketplace and registry of React and Tailwind components, templates, shadcn themes, shaders, icons, apps. Counts at fetch: about 12,000 components, 516 templates, 1,068 themes, 429 shaders, 29,000 icons, 138 apps.
- Delivery STATED: shadcn registry format with CLI; a "Copy prompt" button for coding agents (Claude Code, Cursor, Codex, Lovable); MCP and CLI pages. Source of some components needs a free account.
- Plans STATED: free tier with limited daily copies; paid from about 6 USD per month billed yearly. Verify current limits before relying on them.
- Categories STATED: animated heroes, shaders, backgrounds, gradients, footers, buttons, AI chat, cards and grids, navigation, login.
- Items from the guide:
  - 3D Marquee (author Manu Arora, originally from Aceternity UI): takes an `images` array; depends on `motion`
  - Animated Marquee Hero (hero-3): tagline, title, description, ctaText, images; depends on framer-motion
  - Text Marquee and Logo Cloud Marquee: not opened in detail
- License per component: UNKNOWN on item pages. Components come from many authors; check each author and the Terms page.

## Uiverse  https://uiverse.io/
- What STATED: community library of UI elements, free for personal and commercial use; page footer says elements are MIT licensed.
- Formats STATED: HTML/CSS, Tailwind, React, Figma.
- Categories SEEN: buttons, checkboxes, toggle switches, cards (1,183), loaders (1,220), inputs, radio buttons, forms, patterns, tooltips. Filters: Tailwind or CSS, theme, sort (default randomized). Tags: neumorphism, 3d, gradient. Items have auto-names like adjective-animal-number.
- Best for: plain HTML sites, because pure CSS elements drop in without a framework.
- Caution: quality varies by author, test contrast and focus states.

## ThreeUI  https://threeui.com/
- What STATED: three.js based catalog of heroes, backgrounds, sections, buttons, text and motion pieces, landing templates, 3D assets. Open source claim with about 6k stars. Pricing page exists: license and pricing UNKNOWN.
- Stack STATED: three.js, WebGL and WebGL2, some WebGPU, shaders, EffectComposer with UnrealBloom, procedural geometry, point clouds. Smooth-scroll and ScrollTrigger style libraries appear likely: UNKNOWN.
- Hero families (names are the catalog's): Orrery, Cortexa (point-cloud bust, pointer torch), Betawise (globe, particles, liquid-metal CTA), Tidecrest (terrain with bloom), Skyfield (scroll-driven descent), ThreeUI Rings, Tideform (pointer ripples, click ignition), Aureon Markets, Quadrix (inertial drag), Cinder K1 (keyboard hero), Emberline, Velara Vortex, Anima, Foldwork, Everbloom.
- Background families: Flower Field, ASCII Field, Trochil (particles), Cortexa, Cathode, Meridian Earth, Tidecrest Terrain, Emberline Vortex, Predictive Arc, Liquid Form (raymarched, likely heavy), Constellation Field, Portal Field, Spark Badge, Purple Desert, Orbital Dust, Terrain Plume.
- Interaction vocabulary SEEN in descriptions: pointer reaction (most common), scroll-driven descent (Skyfield), drag, click ignition, keystroke feedback, blur-to-sharp entrance, ambient drifting particles.
- Performance cues STATED: FAQ advises responsive canvas sizing, lowering heavy detail, honoring reduced motion, and providing a static fallback. Heaviest examples mention 390k points and 8K textures.
- Use rule: one ThreeUI-style hero per page at most. Always ship a static image fallback and pause rendering off screen. Test on a mid-range phone.
