# Magic UI catalog (analyzed 2026-12-12, 78 components)

Facts from the public registry (`/r/<slug>.json`) and the GitHub LICENSE.md. Descriptions written fresh in Korean.

## License
MIT (LICENSE.md: "MIT License, Copyright (c) Magic UI"). Keep the notice. Magic UI Pro blocks and templates are a separate paid product with their own terms.

## Install
`pnpm dlx shadcn@latest add @magicui/<slug>` (npm/yarn/bun equivalents). Needs a shadcn-style project: React, Tailwind, `cn` util at `@/lib/utils`. Check the generated import path (`@/components/ui/<slug>`).

## Tech legend
C = canvas, GL = WebGL, RM = reduced motion handled in code. Most items are DOM/SVG + Tailwind. Only marquee, meteors, orbiting-circles, ripple, shimmer-button, sparkles-text, scroll-based-velocity, dia-text-reveal, dither, floating-3d-particles, icon-cloud, retro-grid handle reduced motion themselves. Add `motion-reduce:` classes or a media query for the rest.

## Catalog
| Group | Slug | Deps | Tech | 한 줄 설명 |
|---|---|---|---|---|
| Text | animated-gradient-text | - | | 그라디언트가 흐르는 글자 |
| Text | animated-shiny-text | - | | 글자 위 광택이 지나감 |
| Text | aurora-text | - | | 오로라 색 글자 |
| Text | comic-text | motion | | 만화풍 튀어나오는 글자 |
| Text | dia-text-reveal | motion | RM | 색 띠가 쓸고 지나가며 드러남 |
| Text | hyper-text | motion | | 글자가 섞이다 확정 |
| Text | kinetic-text | - | | 호버 시 글자 굵기 변화 |
| Text | line-shadow-text | motion | | 움직이는 사선 그림자 |
| Text | morphing-text | - | | 단어가 형태를 바꾸며 교체 |
| Text | number-ticker | motion | | 숫자 카운트 업·다운 |
| Text | sparkles-text | motion | RM | 반짝이 글자 |
| Text | spinning-text | motion | | 원형 회전 텍스트 |
| Text | text-3d-flip | motion | | 호버 시 글자 3D 뒤집기 |
| Text | text-animate | motion | | 여러 등장 방식 텍스트 |
| Text | text-reveal | motion | | 스크롤 따라 글자가 밝아짐 |
| Text | typing-animation | motion | | 타이핑 |
| Text | word-rotate | motion | | 세로로 단어 교체 |
| Text | video-text | - | | 글자 안에 영상 |
| Text | highlighter | motion rough-notation | | 손으로 그은 형광펜 |
| Buttons | shimmer-button | - | RM | 테두리 빛이 도는 버튼 |
| Buttons | shiny-button | motion | | 광택 버튼 |
| Buttons | rainbow-button | - | | 무지개 테두리 버튼 |
| Buttons | pulsating-button | - | | 맥박 치는 버튼 |
| Buttons | ripple-button | - | | 클릭 물결 |
| Buttons | interactive-hover-button | - | | 호버 시 화살표 전환 |
| Buttons | animated-theme-toggler | lucide-react | | View Transitions 다크모드 전환 |
| Cards/Layout | bento-grid | @radix-ui/react-icons, button | | 기능 소개 벤토 그리드 |
| Cards/Layout | magic-card | motion | | 커서 스포트라이트 카드 |
| Cards/Layout | neon-gradient-card | - | | 네온 테두리 카드 |
| Cards/Layout | tweet-card | react-tweet | | 트윗 카드 |
| Cards/Layout | animated-list | motion | | 알림처럼 순차 등장 목록 |
| Cards/Layout | avatar-circles | - | | 겹친 아바타 |
| Cards/Layout | file-tree | - | | 폴더 구조 표시 |
| Cards/Layout | code-comparison | shiki @shikijs/transformers | | 코드 비교 |
| Cards/Layout | terminal | - | | 터미널 연출 |
| Motion | marquee | - | RM | 무한 스크롤 띠(로고·후기) |
| Motion | blur-fade | motion | | 흐림 페이드 등장 |
| Motion | animated-beam | motion | | 요소 사이를 잇는 빛줄기 |
| Motion | orbiting-circles | - | RM | 궤도를 도는 아이콘 |
| Motion | border-beam | motion | | 테두리를 도는 빛 |
| Motion | shine-border | - | | 빛나는 테두리 |
| Motion | dock | motion | | macOS 독 |
| Motion | lens | motion | | 확대 렌즈 |
| Motion | pointer | motion | | 커스텀 포인터 |
| Motion | smooth-cursor | motion | | 스프링 커서 |
| Motion | cool-mode | - | | 클릭 시 입자 |
| Motion | confetti | canvas-confetti | C | 축하 폭죽 |
| Motion | scroll-progress | motion | | 상단 진행 바 |
| Motion | scroll-based-velocity | motion | RM | 스크롤 속도 텍스트 띠 |
| Motion | hero-video-dialog | motion | | 히어로 영상 모달 |
| Motion | animated-circular-progress-bar | - | | 원형 게이지 |
| Motion | backlight | - | | 이미지·영상 뒤 발광 |
| Motion | glare-hover | - | | 호버 광택 |
| Backgrounds | dot-pattern | - | | 점 패턴(SVG) |
| Backgrounds | grid-pattern | - | | 격자 패턴(SVG) |
| Backgrounds | animated-grid-pattern | motion | | 칸이 깜빡이는 격자 |
| Backgrounds | interactive-grid-pattern | - | | 호버 반응 격자 |
| Backgrounds | hexagon-pattern | - | | 육각 패턴 |
| Backgrounds | striped-pattern | - | | 사선 패턴 |
| Backgrounds | flickering-grid | - | C | 깜빡이는 점 격자 |
| Backgrounds | retro-grid | - | C GL RM | 레트로 원근 격자 |
| Backgrounds | ripple | - | RM | 동심원 파동 |
| Backgrounds | meteors | - | RM | 유성 |
| Backgrounds | particles | - | C | 입자 |
| Backgrounds | floating-3d-particles | - | C RM | 원근 입자장 |
| Backgrounds | light-rays | motion | | 위에서 내려오는 빛줄기 |
| Backgrounds | warp-background | motion | | 시공간 왜곡 카드 배경 |
| Backgrounds | noise-texture | - | | SVG 노이즈 |
| Backgrounds | dither | - | C GL RM | 디더링 점 |
| Backgrounds | glyph-matrix | - | C | 글리프 매트릭스 |
| Backgrounds | progressive-blur | - | | 스크롤 가장자리 흐림 |
| Visual | globe | cobe motion | C GL | 회전 지구본 (Heavy) |
| Visual | icon-cloud | lucide-react | C RM | 3D 아이콘 구름 |
| Visual | dotted-map | svg-dotted-map | | 점 지도 |
| Visual | pixel-image | - | | 픽셀화 이미지 |
| Mockups | iphone, android, safari | - | | 기기·브라우저 목업 |

## Prop facts for common picks
| Component | Props (default) |
|---|---|
| marquee | reverse(false) pauseOnHover(false) vertical(false) repeat(4); speed via `--duration` |
| blur-fade | duration(0.4) delay(0) offset(6) direction("down") inView(false) inViewMargin("-50px") blur("6px") |
| magic-card | mode("gradient"/"orb") gradientSize(200) gradientColor(#262626) gradientOpacity(0.8) gradientFrom(#9E7AFF) gradientTo(#FE8BBB) |
| animated-beam | containerRef fromRef toRef curvature(0) reverse(false) duration(5) pathColor(gray) pathWidth(2) pathOpacity(0.2) gradientStartColor(#ffaa40) gradientStopColor(#9c40ff) |
| orbiting-circles | reverse(false) duration(20) delay(10) radius(160) path(true) iconSize(30) speed(1) |

## Landing page recipe (Magic UI only)
Hero: text-animate or word-rotate headline + shimmer-button CTA + safari mockup with screenshot → logo marquee → bento-grid features with magic-card hover → animated-beam integrations → number-ticker stats → marquee testimonials (two rows, opposite directions) → CTA with ripple background.
