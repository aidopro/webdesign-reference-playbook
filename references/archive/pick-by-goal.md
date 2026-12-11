# Pick by goal

| Page goal | Study (inspiration) | Effect candidates | Stack fit |
|---|---|---|---|
| Strong first screen for a product | Supahero dark SaaS and big-type heroes | Blur Fade, Split Text, Aurora | React: all. Plain HTML: port or write CSS |
| Trust strip under hero | Supahero logo-row pattern | Marquee (Magic UI), Logo Cloud Marquee (21st.dev) | Plain HTML: CSS marquee recipe in `motion-recipes.md` |
| Feature explanation | Refero "UX patterns" and "stats" | Animated Beam, Orbiting Circles, Magic Card | React + Tailwind |
| Korean corporate site | GDWEB winners by sector, menu structure | restrained entrances only | any |
| Booking or sign-up flow | Refero flows: signing up, booking, subscribing | none needed, focus on clarity | any |
| Pricing page | Refero "billing and plans", "trial and freemium" | subtle hover cards | any |
| Creative or portfolio impact | Webzibition entries | ThreeUI hero, Image Trail, own Codrops-style hover reveal | heavy, test on phone |
| Small delight | Uiverse buttons and loaders | Click Spark, CSS buttons | plain HTML ok |
| Plain static site | Uiverse (MIT stated) | CSS-only elements, recipes file | no build step |

Selection limits: one signature effect per page; ThreeUI-class hero only when the brand is creative and the audience is on desktop or good phones; always keep a static fallback.

License quick map (verify before shipping):
- Uiverse: MIT stated on the site
- React Bits: MIT + Commons Clause (read): use in sites/apps OK, selling the components themselves not OK
- Magic UI: MIT (read)
- 21st.dev: each component's own license + credit author; 21st demo media not reusable (Terms read)
- ThreeUI: Community free; Pro paid, commercial use OK, no resale of source
- Codrops: not reusable without explicit permission
