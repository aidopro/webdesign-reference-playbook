# Self-review rubric (100 points)

Built on the four areas Korean award juries (GDWEB) score, plus the playbook's QA. Score before delivery; report the score with one line of evidence per item.

| Area | Item | Points | Pass looks like |
|---|---|---|---|
| Visual design (30) | Concept fits purpose and target | 10 | one sentence explains why this look suits this business and audience |
| | Typography | 10 | clear scale (H1 at least 4x body), max 2 families, Korean `keep-all`, comfortable line height |
| | Originality | 10 | at least one memorable element that is not a stock template move |
| Information (30) | Components quality | 8 | icons, cards, buttons share one style and radius |
| | Layout and access | 12 | key action reachable in one tap from the first screen; logical section order |
| | Usability and readability | 10 | contrast 4.5:1, touch targets 44px, no horizontal scroll at 375px |
| Technology (20) | Purposeful interaction | 10 | every motion has a job (guide, confirm, reveal); reduced-motion version exists |
| | Modern technique, light weight | 10 | one signature effect at most, lazy media, no unused libraries |
| Identity (20) | Visual identity | 10 | brand color, logo and type used consistently |
| | Verbal identity | 10 | headline and CTA say something specific to this brand; passes slop scan |

Scoring rule: below 70 = not ready. 70–84 = ship with listed fixes. 85+ = portfolio grade.
Static checks (`qa_check.py`, `slop_scan.py`) feed the usability, technology and verbal items but do not replace looking at the page.
