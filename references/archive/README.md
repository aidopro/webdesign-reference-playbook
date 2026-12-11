# Reference archive (analyzed once, stored here)

Snapshot date: 2026-12-12 (second, deeper pass in a real browser; registries read for every component). Method: each site and its sub-pages were read once; the findings were rewritten as notes. No page text, images, or source code was copied.

## Rule for the agent

1. Use these files as the source of truth. Do not reopen the reference sites during a normal build.
2. Reopen a site only when the user asks for a refresh, or when a needed fact is marked `UNKNOWN` below (for example a component's license) and it matters for the task. After reopening, update the archive and the snapshot date.
3. Treat anything older than 90 days as possibly stale for prices, plan limits, counts and component lists. Design principles stay valid longer.
4. Never paste a library's source into this archive. Store names, install commands, parameters, license facts, and principles written in your own words.

## Files

| File | Covers |
|---|---|
| `design-galleries.md` | Supahero hero archetypes A–G, Webzibition tag trends, GDWEB taxonomy and jury criteria, Refero taxonomy and flow checklists |
| `react-bits.md` | all 221 React Bits components: deps, tech, key props, Korean notes, license |
| `magic-ui.md` | all 78 Magic UI components: deps, tech, props, landing recipe, license |
| `other-libraries.md` | 21st.dev terms, Uiverse, ThreeUI plans and rules |
| `codrops-effects.md` | Codrops effect ideas in neutral terms, licensing warning |
| `pick-by-goal.md` | goal to reference and effect, license quick map |
| `review-rubric.md` | 100-point self-review based on GDWEB jury criteria |

## Confidence labels

- `SEEN`: observed directly on the page or in the browser
- `STATED`: the site says so (claims, counts, license wording)
- `UNKNOWN`: the page did not show it; do not assume
