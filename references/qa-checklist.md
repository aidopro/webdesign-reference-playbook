# Manual QA checklist

Mark each item TESTED / NOT TESTED in the final report. Source-level checks come from `scripts/qa_check.py`; everything below needs a browser.

## Viewports: 375, 768, 1280 px
- [ ] No horizontal scroll (`document.documentElement.scrollWidth <= innerWidth`)
- [ ] No clipped or overlapping text, long Korean strings wrap cleanly
- [ ] Touch targets at least 44 x 44 px, with spacing
- [ ] Sticky headers and menus do not cover content or anchors
- [ ] Hero fits first screen without hiding the CTA

## Motion
- [ ] 60 fps feel on scroll and hover, no layout shift while animating
- [ ] Reduced motion setting shows a static, complete page
- [ ] Touch devices reach all hover-revealed content
- [ ] Animation never delays content the user needs

## Performance
- [ ] Images sized, lazy-loaded below the fold, hero under budget
- [ ] Fonts: at most 2 families, `font-display: swap`
- [ ] No unused effect libraries left in the bundle
- [ ] Heavy canvas/WebGL pauses off screen

## Accessibility
- [ ] One H1, ordered headings, landmarks
- [ ] Contrast at least 4.5:1 body text
- [ ] Visible focus ring, full keyboard path through menu and forms
- [ ] Alt text on informative images, empty alt on decorative ones
- [ ] Form fields have labels

## Content and legal
- [ ] No third-party images, logos or copy left over from references
- [ ] Licenses of used effects recorded
- [ ] Copy passed the unslop scan and claims are verifiable
