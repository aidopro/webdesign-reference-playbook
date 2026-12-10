# Motion recipes (plain HTML/CSS/JS)

Drop-in patterns that satisfy the playbook rules: touch fallback and reduced motion.

## Reduced motion, global switch

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

## Hover only where hover exists

```css
.card { transition: transform .25s ease-out; }
@media (hover: hover) and (pointer: fine) {
  .card:hover { transform: translateY(-4px); }
}
/* touch: show the revealed content by default or on tap */
@media (hover: none) {
  .card .reveal { opacity: 1; transform: none; }
}
```

## Scroll reveal (no library)

```html
<section class="reveal">...</section>
<style>
  .reveal { opacity: 0; transform: translateY(16px); transition: opacity .6s ease-out, transform .6s ease-out; }
  .reveal.in { opacity: 1; transform: none; }
  @media (prefers-reduced-motion: reduce) { .reveal { opacity: 1; transform: none; transition: none; } }
</style>
<script>
  const io = new IntersectionObserver((es) => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.15 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
</script>
```

If JavaScript fails, content must still be visible: add `<noscript><style>.reveal{opacity:1;transform:none}</style></noscript>`.

## Infinite marquee (logo strip)

```css
.marquee { overflow: hidden; }
.marquee__track { display: flex; gap: 48px; width: max-content; animation: scroll 30s linear infinite; }
.marquee:hover .marquee__track { animation-play-state: paused; }
@keyframes scroll { to { transform: translateX(-50%); } }
@media (prefers-reduced-motion: reduce) { .marquee__track { animation: none; flex-wrap: wrap; width: auto; } }
```
Duplicate the item list once inside the track so the loop is seamless.

## Heavy effects (WebGL, three.js, shaders)

- Pause rendering when the tab is hidden or the canvas is off screen (IntersectionObserver).
- Cap pixel ratio at 2, lower on small screens.
- Provide a static image fallback for reduced motion and for devices without WebGL.
- Test on a mid-range phone, not only a desktop GPU.
