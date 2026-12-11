# Codrops effects (snapshot 2026-12-12)

License status: no license shown on the demo pages or the GitHub repo page for Repetition Hover. One tutorial page carries `noai, noimageai` robots meta and links only to a License page. Treat the code as not reusable. Do not copy code, text or images. Below are effect ideas described in neutral terms; implement them independently.

| Demo | Idea (neutral description) | Independent build hint |
|---|---|---|
| Repetition Hover | on hover, stacked copies of an image scale up and down in sequence | N layered copies of the same image, `transform: scale()` with staggered delays, trigger on `pointerenter` only when `(hover: hover)` |
| Repeating Image Transition | page or image transition that repeats the image as layers during the change | clip-path or mask layers with staggered timing |
| Smooth Scrolling Image Effects | numbered sections with image effects driven by smooth scroll | smooth-scroll library plus scroll-linked transforms; keep native scroll when reduced motion is set |
| Inline Hover Reveals | text rows reveal an image on hover | absolutely positioned image following the pointer, hidden on touch |
| Hover Motion Intro | image grid reacts to pointer movement, filter animation, enter button expands the center image to full screen | grid moves by small pointer-based offsets; full-screen step can use a FLIP technique (measure, move, animate) |

Facts STATED by the tutorial page: it uses GSAP, and the idea draws on pointer-reactive text rows seen on another studio's site.

Touch and accessibility rule for all of these: hover reveals need a tap alternative or a static state, and a reduced-motion version.
