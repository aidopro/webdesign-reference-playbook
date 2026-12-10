# Unslop for web copy

Goal: copy that reads like a competent person who knows the business wrote it. Not a disguise, not dumbed down.

If the full skill is available, use it too: `npx skills add https://github.com/cursor/plugins --skill unslop`. These rules are a compact, web-focused set so the playbook works without it.

## Process

1. Extract all visible text: headings, buttons, body, alt, meta description, error messages.
2. Scan with `scripts/slop_scan.py`, then read the flagged lines in context.
3. Rewrite flagged lines. Keep meaning, facts, names, numbers.
4. Replace each vague claim with something concrete or delete it.
5. Re-read aloud once. Cut anything a real owner would not say.

## English patterns to remove

- Openers: "In today's fast-paced world", "Welcome to", "Let's dive in", "Here's the thing"
- Empty intensity: "seamless", "cutting-edge", "game-changing", "robust", "unlock", "elevate", "leverage", "transform your"
- Rhythm tells: three-item lists by reflex, "not just X, but Y", rhetorical question then answer, repeated short fragment sentences
- Punctuation tells: em dashes used as a tic, stacked colons, emoji bullets
- Closers: "Ready to take the next step?" with no specifics

## Korean patterns to remove

- Empty superlatives: 혁신적인, 차별화된, 최상의, 최고의 서비스, 프리미엄, 압도적인
- Stock phrases: ~의 새로운 기준, ~를 넘어 ~로, 단순한 ~가 아닌, 원스톱 솔루션, 고객 감동, 한 차원 높은
- CTA filler: 지금 바로 경험해 보세요, 놓치지 마세요, 새로운 가능성을 열어 드립니다
- Translated-sounding structure: "~를 통해 ~할 수 있습니다" stacked in every sentence, "~에 대한", "~의 경우에는" padding
- Over-formal piling of nouns: "서비스 제공 및 운영 관리 지원 체계"

## Replace with

| Slop | Specific |
|---|---|
| 최고의 품질을 제공합니다 | 자체 공방에서 직접 검수합니다 (if true) |
| 혁신적인 솔루션 | 예약부터 결제까지 3단계 |
| Seamless experience | Book in under a minute |
| 고객 만족을 최우선으로 | 문의 후 평균 30분 내 답변 (only with real data) |

## Rules that protect the client

- Every number, ranking, award or time claim needs a source from the client. Flag the rest with `[VERIFY]`.
- Do not invent testimonials, customer counts or certifications.
- Keep the brand's actual voice if the client has one.
- Keep CTA verbs concrete: 예약하기, 견적 받기, Get a quote.
