# webdesign-reference-playbook

An agent skill for building web pages from curated references: pick a reference, extract principles, check an effect's code and license, apply it, then verify on real viewports and report what was and was not tested. It starts by looking for existing skills (find-skills) and ends with an unslop pass on all copy.

Based on the CORE CLASS guide "감각적인 웹사이트를 만드는 레퍼런스 10곳" and the sites it links to.

## Install

```bash
npx skills add aidopro/webdesign-reference-playbook -g -y
```

Or copy this folder to `~/.claude/skills/webdesign-reference-playbook`.

## What is inside

| Path | Purpose |
|---|---|
| `SKILL.md` | the workflow: discover skills, intake, reference choice, effect protocol, build rules, QA, report, unslop |
| `references/sites.md` | short catalog of the 10 reference sites with URLs |
| `references/archive/` | one-time analysis of the sites (galleries, libraries, install, props, licenses, pick-by-goal) so the sites need not be reopened |
| `references/prompts.md` | 3 guide prompts written out in full plus 2 add-ons |
| `references/motion-recipes.md` | reduced motion, touch-safe hover, scroll reveal, marquee, WebGL rules |
| `references/qa-checklist.md` | manual 375/768/1280 checklist |
| `references/unslop-copy.md` | English and Korean copy rules |
| `scripts/qa_check.py` | static HTML checks (stdlib only) |
| `scripts/slop_scan.py` | flags slop phrases in visible copy |

## Try the scripts

```bash
python3 scripts/qa_check.py examples/sample.html
python3 scripts/slop_scan.py examples/sample.html
```

## Limits

Some reference sites returned only metadata when fetched (GDWEB, Refero, Supahero, Codrops Webzibition), so their visual traits are marked unverified and the skill tells the agent to open entries and observe. License terms of individual effects must be confirmed at the source.

## License

MIT

## Showcase

`docs/index.html` is a single-file Before/After page that scores two sample pages live in the browser with the same checks as the scripts. Enable GitHub Pages (Settings, Pages, branch `main`, folder `/docs`) to publish it.
