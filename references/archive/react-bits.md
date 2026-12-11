# React Bits catalog (analyzed 2026-12-12, 221 components)

Source of facts: the site's public shadcn registry (`/r/<Name>-<VARIANT>.json`), read once per component. Dependencies, rendering tech and prop names below are facts about each component's API. Descriptions are written fresh, in Korean, as selection notes. No source code is stored.

## License (LICENSE.md, read in full)
MIT + Commons Clause. Allowed: use, modify, publish **as part of an application, website or product**, commercial included. Forbidden: selling, sublicensing or redistributing the components themselves (alone, bundled, or ported), and reselling exports from their tools as packs. Keep the copyright notice in copies.
Practical meaning: client websites, paid apps = OK. A template pack, UI kit, or "port of React Bits to Vue" for sale = not OK.

## Install
- `npx shadcn@latest add @react-bits/<Name>-<VARIANT>`  (VARIANT = JS-CSS, JS-TW, TS-CSS, TS-TW)
- `npx jsrepo@latest add https://reactbits.dev/r/<Name>-<VARIANT>`
- `<Name>` is the PascalCase of the slug: `split-text` -> `SplitText`, `ascii-text` -> `ASCIIText` may differ; check the page.
- The registry dependency list was empty for most WebGL items: they draw with raw WebGL and need no package. Some use `ogl` or `three`.

## Legend
Tech: GL = WebGL, C2 = canvas 2D, DOM = HTML/CSS only. RM = handles prefers-reduced-motion in code. Heavy = keep to one per page and pause off screen.
Deps: `-` = none beyond React. `hi` = @hugeicons/react + @hugeicons/core-free-icons.

## Dependency summary
| Dependency | Components |
|---|---|
| gsap | SplitText(+@gsap/react), Shuffle(+@gsap/react), ImageTrail, ScrollReveal, ScrollFloat, TextType, AnimatedContent, FadeContent, StaggeredMenu, BubbleMenu, AccordionGallery, DepthCarousel, MaskedHeading, FoldText, StrokeText, TextLoop, ScrambledText, MorphSlider(+ogl) |
| motion | BlurText, CountUp, RotatingText, DecryptedText, CircularText, TrueFocus, ScrollVelocity, Stack, most Micro items |
| three | BlobCursor, Hyperspeed, ColorBends, Lanyard, PaperCrumple; ModelViewer adds @react-three/fiber + drei |
| ogl | CrystalizedBall, DitherVeil, ElectricLogo, RippleDistortion, MicroSlats, PatternWaves, FlexCarousel, WarpText, MorphSlider |
| matter-js | FallingText, FolderFloat |
| @use-gesture/react | DomeGallery |
| vgpu | AeroShards, ShapeWaves |
| hugeicons | MagicBento, CardNav, FlowingMenu, Masonry, Carousel, Stepper, ProfileCard, CardSwap, AnimatedList, ElasticSlider, ReflectiveCard, many Micro items |
| none | everything else (Aurora, Silk, Galaxy, Particles, Orb, LightRays, DotGrid, ClickSpark, LogoLoop, SpotlightCard, TiltedCard, ...) |

## Text animations (33)
| Slug | Deps | Tech | 한 줄 설명 | Key props |
|---|---|---|---|---|
| split-text | gsap @gsap/react | DOM RM | 글자·단어 단위로 쪼개 순차 등장 | text splitType delay duration ease from to threshold |
| blur-text | motion | DOM | 흐린 상태에서 또렷해지며 등장 | text animateBy direction delay threshold |
| shiny-text | - | C2 RM | 글자 위로 빛줄기가 지나감 | text color shineColor speed angle |
| gradient-text | - | DOM RM | 글자 안 그라디언트가 흐름 | colors animationSpeed variant angle |
| count-up | motion | DOM RM | 숫자가 목표값까지 올라감 | to from duration separator startWhen |
| rotating-text | motion | DOM RM | 여러 문구를 3D로 돌려가며 교체 | (texts via props) |
| text-type | gsap | DOM RM | 타자기처럼 입력·삭제 반복 | text typingSpeed deletingSpeed loop showCursor |
| decrypted-text | motion | C2 RM | 무작위 글자가 돌다가 실제 문구로 | text speed maxIterations sequential |
| scroll-reveal | gsap | DOM RM | 스크롤에 맞춰 흐림이 풀리며 드러남 | enableBlur baseOpacity blurStrength splitBy |
| scroll-float | gsap | DOM RM | 스크롤에 따라 글자가 떠오르며 이동 | effect splitBy direction |
| scroll-velocity | motion | DOM RM | 스크롤 속도에 따라 빨라지는 텍스트 띠 | baseVelocity damping numCopies |
| true-focus | motion | DOM RM | 문장의 단어에 차례로 초점 | sentence blurAmount borderColor |
| circular-text | motion | DOM RM | 원형으로 배치된 회전 텍스트 | text spinDuration onHover size |
| text-pressure | - | DOM RM | 포인터 근처 글자가 굵기·폭 변형 | fontFamily fontUrl width weight italic |
| variable-proximity | - | DOM RM | 포인터 거리 따라 가변 폰트 변화 | (font settings) |
| glitch-text | - | DOM RM | RGB 분리 글리치 | speed enableShadows enableOnHover mode |
| fuzzy-text | - | C2 RM | 떨리는 노이즈 글자 | fontSize baseIntensity hoverIntensity |
| shuffle | gsap @gsap/react | C2 RM | 글자가 섞이다 제자리 | text |
| falling-text | matter-js | DOM RM | 글자가 무너져 쌓이고 드래그 가능 | trigger gravity bounciness highlightWords |
| curved-loop | - | DOM RM | 곡선 경로를 도는 텍스트 띠, 드래그 | marqueeText speed curveAmount interactive |
| text-loop | gsap | DOM RM | SVG 곡선 위 무한 텍스트 | text shape speed direction |
| text-cursor | - | DOM RM | 커서를 따라 글자·이모지 찍힘 | text mode spacing maxPoints |
| ascii-text | - | GL C2 RM | 아스키로 렌더된 물결 텍스트 | text asciiFontSize charset textColor |
| scrambled-text | gsap | DOM RM | 커서 주변 글자가 뒤섞임 | radius duration scrambleChars |
| masked-heading | gsap | DOM RM | 제목 안으로 이미지·그라디언트가 비침 | text mediaType src parallax |
| particle-text | - | C2 RM | 입자가 모여 글자를 만듦 | text particleSize density intro |
| split-flap-text | - | DOM RM | 공항 출발판처럼 넘어가는 글자 | words flipDuration stagger |
| stroke-text | gsap | DOM RM | 외곽선이 그려진 뒤 채워짐 | strokeColor fillColor drawDuration |
| fold-text | gsap | DOM RM | 접힌 종이가 펴지듯 줄 등장 | splitBy foldStyle foldAngle |
| echo-text | - | DOM RM | 잔상이 뒤따르다 하나로 합쳐짐 | echoes lag offset fade |
| depth-text | - | DOM RM | 층층이 돌출된 입체 글자, 시차 | layers depth tilt pointerTracking |
| warp-text | ogl | GL C2 RM | 포인터 주변에서 굴절·왜곡 | container width height |
| tech-text | - | C2 RM | 커서 아래 글자가 점선 경로로 | fontFamily accentColor reach |

## Animations (39)
| Slug | Deps | Tech | 한 줄 설명 | Key props |
|---|---|---|---|---|
| animated-content | gsap | DOM RM | 스크롤 진입 시 슬라이드·흐림·틸트로 등장하는 래퍼 | distance direction duration blur stagger |
| fade-content | gsap | DOM RM | 스크롤 진입 페이드 래퍼(흐림·그레인 등 변형) | effect blur duration threshold once |
| logo-loop | - | DOM RM | 로고 무한 띠, 호버 시 멈춤 | (logos, speed) |
| click-spark | - | C2 RM | 클릭마다 불꽃 퍼짐 | (sparkColor, size) |
| magnet | - | DOM RM | 요소가 커서 쪽으로 끌렸다 돌아옴 | padding magnetStrength maxOffset spring |
| glare-hover | - | DOM RM | 커서 방향으로 광택이 쓸고 지나감 | glareColor glareAngle glareSize |
| star-border | - | C2 RM | 버튼 테두리를 따라 별빛이 돎 | color duration thickness |
| electric-border | - | GL C2 RM | 요소 주변 전류 테두리 | color glowColor speed chaos |
| gradual-blur | - | DOM | 가장자리 점진적 흐림(헤더·캡션) | position strength layers curve |
| image-trail | gsap | DOM RM | 커서 뒤로 이미지가 이어짐 | items size threshold lifetime |
| pixel-transition | - | C2 RM | 픽셀로 덮었다 내용 교체 | firstContent secondContent gridSize |
| pixel-swap | - | DOM RM | 진입 지점부터 픽셀 단위로 새 내용 | firstContent secondContent pattern |
| target-cursor | react-dom | DOM RM | 버튼을 조준선 모서리가 감싸는 커서 | targetSelector spinDuration hideDefaultCursor |
| crosshair | - | C2 RM | 좌표 표시 십자선 커서 | color thickness showCoordinates |
| glow-cursor | - | GL C2 RM | 커서에서 빛이 흘러나옴 | color intensity trailWidth |
| ghost-cursor | - | GL RM | 연기 같은 빛이 커서를 따라감 | color size trailLength |
| blob-cursor | three | GL RM | 액체금속 방울 커서 (Heavy) | material color size morph |
| splash-cursor | - | GL RM | 유체 시뮬레이션 잉크 커서 (Heavy) | colors intensity size force |
| swarm-cursor | - | GL C2 RM | 입자 떼가 커서를 따라 흐름 | count size shape speed |
| ribbons | - | GL C2 | 커서 뒤로 탄성 리본 | colors thickness length |
| pixel-trail | - | GL C2 | 커서 뒤 픽셀 트레일 | gridSize trailSize maxAge |
| noise | - | C2 RM | 필름 그레인·먼지 오버레이 | opacity size fps blendMode |
| cubes | - | GL C2 RM | 커서를 바라보는 3D 큐브 격자 | gridSize faceColor maxAngle |
| cursor-grid | - | GL RM | 커서 지나간 칸이 빛났다 사라짐 | cellSize color radius |
| meta-balls | - | GL RM | 합쳐지고 갈라지는 메타볼 | color speed ballCount |
| metallic-paint | - | GL C2 RM | 로고·글자 위 크롬 액체 흐름 | imageSrc text color speed |
| neon-logo | - | GL C2 RM | 로고를 네온 열지도로 | src text colors heat |
| electric-logo | ogl | GL C2 RM | 로고 외곽 번개 | src color glowColor |
| crystalized-ball | ogl | GL C2 RM | 전기 테두리 유리구슬 | preset color size |
| dither-veil | ogl | GL C2 RM | 디더링 사진을 커서가 원색으로 | src pattern pixelSize revealRadius |
| halftone-reveal | - | GL C2 RM | 하프톤이 커서 아래서 사진으로 | src mode cellSize |
| ripple-distortion | ogl | GL RM | 포인터 물결 왜곡 | src brushSize strength |
| shape-blur | - | GL C2 RM | 커서 아래 렌즈 초점 흐림 | shape src blur lensSize |
| elastic-mesh | - | GL C2 RM | 글자·로고를 눌리는 젤리로 | text src material stiffness |
| laser-flow | - | GL C2 RM | 콘텐츠 위로 쏟아지는 빛줄기 | color intensity beamWidth |
| strands | - | GL RM | 유리구 안에서 꼬이는 빛 가닥 | colors count speed |
| sticker-peel | - | GL C2 RM | 떼어지는 스티커 | imageSrc peelDirection finish |
| scroll-expand | - | DOM RM | 스크롤 시 미디어 프레임이 전체 폭으로 | src mediaType startWidth endRadius |
| orbit-images | - | DOM RM | SVG 경로를 도는 이미지들 | shape radiusX radiusY itemSize |

## Components (48)
| Slug | Deps | Tech | 한 줄 설명 | Key props |
|---|---|---|---|---|
| spotlight-card | - | DOM RM | 포인터 따라 빛 비추는 카드 | spotlightColor intensity spotlightSize |
| tilted-card | - | DOM RM | 커서 쪽으로 기우는 3D 카드 | depth |
| magic-bento | hi | C2 RM | 벤토 그리드 기능 카드, 테두리 빛 | items columns glowColor enableSpotlight |
| chroma-grid | - | DOM RM | 흑백 카드에 스포트라이트로 색 복원 | items columns grayscale |
| border-glow | - | DOM | 커서 방향 따라 테두리 빛 | duration ease |
| pixel-card | - | C2 RM | 호버 시 픽셀이 채워지는 카드 | variant colors pixelSize |
| decay-card | - | GL RM | 포인터에 찢기고 녹는 이미지 카드 | image intensity |
| holo-card | - | GL C2 RM | 홀로그램 포일 트레이딩 카드 | image preset glare |
| profile-card | hi | DOM RM | 기울어지는 프로필 카드 | avatarUrl name title handle |
| reflective-card | hi | GL RM | 카메라·영상 반사 금속 ID 카드 | video cam roughness |
| bounce-cards | - | DOM RM | 부채꼴 사진 카드 | images spread rotation |
| card-swap | hi | DOM RM | 앞 카드가 뒤로 넘어가는 3D 스택 | cardDistance depth |
| stack | motion | DOM RM | 드래그로 넘기는 카드 더미 | cards spread depth |
| scroll-stack | - | DOM RM | 스크롤 시 카드가 고정되며 쌓임 | children itemClassName |
| carousel | hi | DOM RM | 스와이프 카드, 전환 5종 | (items, transition) |
| circular-carousel | - | DOM RM | 3D 링 이미지 회전 | value |
| depth-carousel | gsap | DOM RM | 깊이 레일 위 카드 | items cardWidth depth |
| flex-carousel | ogl | GL C2 RM | 가장자리 유리 굴절 무한 이미지 줄 | value |
| infinite-spiral | - | DOM RM | 나선형 3D 이미지 | items speed radius |
| morph-slider | ogl gsap | GL RM | 이미지 사이 녹아드는 전환 | items transition duration |
| circular-gallery | - | GL C2 RM | 휘어진 갤러리, 드래그·스크롤 | items bend scrollSpeed |
| dome-gallery | @use-gesture/react | DOM | 반구형 3D 갤러리 | images minRadius maxRadius |
| flying-posters | - | GL C2 RM | 스크롤 시 비틀리는 포스터 열 | items distortion |
| drift-wall | - | DOM RM | 원근 벽 타일이 흘러감 | items columns tilt |
| masonry | react-dom hi | DOM RM | 메이슨리 갤러리 + 라이트박스 | items columns gap stagger |
| accordion-gallery | gsap | DOM RM | 호버·포커스로 펼쳐지는 패널 | items expandRatio orientation |
| infinite-menu | - | GL C2 RM | 드래그하는 이미지 구체 메뉴 | items tileSize |
| dock | react-dom | DOM RM | macOS식 확대 독 | (items) |
| pill-nav | - | DOM RM | 알약형 내비, 라벨 롤오버 | logo items activeHref theme |
| card-nav | hi | DOM RM | 열리면 카드 줄이 되는 내비 | logo items cta |
| gooey-nav | - | GL RM | 활성 알약이 끈적하게 이동 | items activeIndex |
| bubble-menu | gsap | DOM | 원형 확장 메뉴 | logo items menuBg |
| staggered-menu | gsap | DOM | 순차 등장 풀스크린 메뉴 | position colors items |
| flowing-menu | hi | DOM RM | 행 사이를 미끄러지는 띠 메뉴 | items speed |
| line-sidebar | - | DOM | 커서 근접 시 항목 이동 사이드바 | items accentColor |
| animated-list | hi | DOM RM | 행이 튀어나오는 목록, 방향키 | items enableArrowNavigation |
| stepper | hi | DOM RM | 다단계 진행 표시 | children |
| counter | - | DOM RM | 주행계식 숫자 롤링 | value locale prefix suffix |
| elastic-slider | hi | C2 RM | 고무처럼 늘어나는 슬라이더 | value maxValue isStepped |
| option-wheel | - | DOM | 곡선 옵션 피커 | items onChange |
| curved-input | - | DOM | 호 모양 입력창 | value placeholder buttonText |
| folder | - | GL C2 RM | 열리는 폴더 | title description |
| glass-surface | - | GL C2 | 뒤를 굴절시키는 유리 패널 | width height blur displace |
| glass-icons | - | GL C2 RM | 유리 아이콘 그리드 | items size refraction |
| fluid-glass | - | GL C2 RM | 제목·이미지를 굴절하는 3D 유리 (Heavy) | text src shape |
| specular-button | - | GL C2 RM | 가장자리 반사 유리 버튼 | tint blur intensity |
| lanyard | three | GL C2 RM | 끈에 매달린 3D 배지 (Heavy) | frontImage backImage strapLength |
| model-viewer | @react-three/fiber drei three | GL RM | 3D 모델 뷰어 | url |

## Micro interactions (34) — 앱·대시보드 UI용
| Slug | Deps | 한 줄 설명 |
|---|---|---|
| hold-button | - | 누르고 있으면 채워지는 확인 버튼 |
| slide-commit | motion hi | 밀어서 확인, 진행 후 완료 |
| fuse-button | hi | 완료 후 실행 취소 타이머 |
| sling-button | motion hi | 새총처럼 당겨 보내기 |
| pulse-heart | hi icons | 좋아요 버튼 + 카운트 |
| bell-toggle | motion hi | 알림 토글 |
| squish-switch | motion | 눌리는 스위치 |
| spring-check | motion hi icons | 체크 + 취소선 |
| jelly-radio | motion | 선택 시 부풀어 오르는 라디오 칩 |
| rubber-segment | motion | 고무 썸 세그먼트 컨트롤 |
| glide-select | hi | 하이라이트가 미끄러지는 셀렉트 |
| scrub-field | motion | 드래그로 숫자 조절 |
| comet-dial | motion | 각도로 돌리는 다이얼 |
| wake-slider | motion | 막대형 범위 슬라이더 |
| slosh-gauge | - | 액체가 출렁이는 게이지 |
| code-slots | motion hi | 인증번호 입력, 붙여넣기·SMS 자동완성 |
| peek-rating | hi | 별점 |
| swipe-row | motion hi | 스와이프로 액션·삭제 |
| swipe-toast | motion hi | 스와이프로 닫는 토스트 |
| warm-tooltip | react-dom motion | 그룹 툴팁, 첫 지연 후 즉시 |
| flip-card | motion | 3D 뒤집기 카드 |
| tear-ticket | motion | 절취선 티켓 |
| shredder | react-dom | 드래그한 항목을 파쇄 |
| paper-crumple | three | 이미지 구기기 (Heavy) |
| folder-float | matter-js | 폴더에서 메모가 떠오름 |
| branched-menu | hi | 가지형 접이 메뉴 |
| dodge-field | motion | 포인터를 피하는 요소 |
| voice-pill | hi | 녹음 중 이퀄라이저 캡슐 |
| prompt-bar | motion hi | 채팅 입력창(@소스, /명령, 모델 선택) |
| thought-line | motion hi | 추론 단계 헤더 |
| status-mark | motion | 작업 상태 아이콘(대기→진행→완료) |
| call-chip | hi | 도구 호출 칩 + 타이머 |
| lattice-loader | - | 셀 웨이브 로더 |
| refine-frame | hi | 이미지 생성 단계 프레임 |

## Backgrounds (67) — 모두 Heavy 취급. 페이지당 하나, 화면 밖에서 정지, 정적 대체 이미지.
Deps `-` unless noted. Nearly all are GL with RM handling and pointer reaction.

| Group | Slugs (deps) | 분위기 |
|---|---|---|
| 오로라·부드러운 빛 | aurora, soft-aurora, dark-veil, silk, plasma, iridescence, grainient, gradient-waves, light-pillar | 차분·고급, SaaS·브랜드 히어로 |
| 광선 | light-rays, side-rays, beams, prismatic-burst, prism, gradient-blinds | 극적·테크 |
| 선·실 | threads, waves, floating-lines, line-waves, flux-lines, ghost-fibers, web-threads, magnet-lines, line-spiral, sliced-waves | 미니멀·에디토리얼 |
| 점·격자 | dot-grid, dot-field, ripple-grid, shape-grid, grid-scan, grid-motion(DOM), pattern-waves(ogl), micro-slats(ogl) | 테크·데이터 |
| 우주·속도 | galaxy, hyperspeed(three), particles, antigravity, pixel-snow, light-tunnel, lightfall | 게임·이벤트 |
| 레트로·CRT | faulty-terminal, crt-warp, letter-glitch, dither, pixel-blast, neon-glyphs, gradient-ascii, scanner, radar, balatro | 개발자·게임·실험 |
| 액체·금속 | liquid-chrome, liquid-ether, molten-metal, ferrofluid, color-bends(three), orb, plasma-wave, holo-mosaic, acid-squares, heatwave | 강렬·제품 |
| 물리·장난 | ballpit, lightning, magic-rings, topography, grid-distortion(이미지), aero-shards(vgpu), shape-waves(vgpu) | 놀이·포트폴리오 |

## Quick picks for this playbook
- 안전한 첫 화면 텍스트: split-text, blur-text, rotating-text, gradient-text
- 숫자 신뢰 요소: count-up, counter
- 로고 띠: logo-loop
- 섹션 진입: animated-content, fade-content, scroll-reveal
- 카드 호버: spotlight-card, tilted-card (터치 기기에서는 정적)
- 내비: pill-nav, card-nav, staggered-menu(모바일 풀스크린)
- 배경 하나만: aurora, soft-aurora, dark-veil, silk, dot-grid
- 피할 것(일반 사업 사이트): 커서 대체류(splash, blob, target), 물리 배경(ballpit) — 산만하고 무거움
