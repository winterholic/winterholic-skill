# 장면 중심 조립 사례집 — 구조·표현·토큰의 분리
2026-12-31 / W1-A 실물 첫 확장. `token-resolution-and-composition.md` 및 UI의 `type-surface-and-expressive-moments.md`와 함께 사용한다.
## 1. 시스템의 표현력은 부품 수가 아니다
원전 비교: Carbon은 생산적/표현적 타이포 역할을 과업의 순간별로 혼합할 수 있게 한다. Atlassian은 표면/그림자·색 역할/강도/상태를 독립적인 의미로 정리한다. 두 시스템의 세부 규칙을 섞어 새 표준으로 만들지 않는다. 공통 전이는 동일한 시각 자산을 쓰더라도 화면의 의도·관계·조작·정보량에 따라 조합이 달라진다는 것.
모델: 공통 기초(색/타입/간격/경계/깊이) → 역할 및 문맥 → 행동/상태 계약이 있는 부품 → 장면별 구성. 특정 장면의 타입/레이아웃을 button에 하드코딩하지 않고 recipe에서 제공. 독립 작업 단위의 카드는 자산 탐색에 적합, 연속 표의 비교축은 운영 업무, 큰 읽기 영역은 편집/브랜드의 서사, 캔버스는 제작 중심.
## 2. 네 장면의 실제 HTML
[scenes.html](../examples/composition-scenes/scenes.html): 자체 제작, 외부 이미지/데이터 없이 실행. 라이트/다크, teal/plum 브랜드 후보, comfortable/compact 밀도와 4개 장면 전환. 실제 색은 CSS custom property 문맥 우선순위로 정해지며 brand×mode의 교차 override를 명시. danger의 의미는 브랜드 변화와 분리. button, dialog, focus, 상태·표면 역할 공유; native modal의 Escape/복귀, studio range와 reset 구현. 이는 full token compiler나 배포용 부품 라이브러리가 아닌 수직 실험이다.
| 장면 | 조립 의도 | 공유/개별 계약 | 근접 실패 |
|---|---|---|---|
| 운영 | 한 번에 비교하고 위험 식별 | 숫자 정렬, 연속 표, 동등 행 조작, 전역 review | 모든 행을 카드로 분할하여 열 비교 상실 |
| 자산 catalog | 이미지/이름 중심의 독립 선택 | 공통 button, 자산별 영역, 동일 inspect | 카드 제거 후 이미지-설명-행동 관계 소실 |
| editorial | 서사/인상과 행동 | expressive title, 읽기 폭, 동일 action | 업무형 스케일 강제 또는 과도한 여백으로 본문/행동 소실 |
| studio | 작업물에 면적/위계를 우선 | 작업 캔버스, inspector, range/reset | 모든 도구를 강조 카드로 만듦 또는 범위 구분 삭제 |
## 3. 실제 검사와 한계
`python examples/composition-scenes/test_scenes.py` (Python Playwright + 시스템 chromium). 4 viewport(320/390/768/1440), 각각 하나의 서로 다른 brand/mode/density 조합에서 네 장면, 합계 16 표본. 전체 데카르트 곱 128은 초기 실행 제한으로 중단; 전부 통과 아님. sampled body 및 보이는 장면 button의 computed foreground/background 대비 최저 8.016, 문서 가로 넘침 없음, 선택 장면 표시, 실제 키보드 Enter/Escape modal 및 초점 복귀, studio ArrowRight/reset 확인, 페이지 오류 없음. 장면 버튼은 테스트 시간을 줄이기 위해 DOM click 호출. 전체 상태/모달/헤더/포커스 대비·스크린리더·실기기/확대·실제 제품 데이터·독립 조립자·미감은 미검증. 자체 screenshot의 구조 직접 관찰; 3행 운영 표/기하학 placeholder/단순 편집은 실제 고품질 제품 사례가 아니다.
다음: 동일 부품 정의를 독립 앱/컴포넌트로 소비하는 과제, 대량 데이터/실제 콘텐츠/다국어, 같은 과업의 서로 다른 철학 A/B/C, 변형·오류·조립 실패와 실제 비용. 상태/기능 및 시각 품질을 독립 평가. 허용 조합의 전수 검사는 위험 기반으로 나눠 실제 재현. 기존 `token_lint.py`의 값 수/중복은 감사 신호만.
## 4. 원전
Carbon Typography Style strategies https://www.carbondesignsystem.com/building-blocks/foundations/typography/style-strategies, Atlassian Color https://atlassian.design/foundations/color/, Elevation https://atlassian.design/foundations/elevation/. 2026-12-31 관련 가이드 본문 직접 읽음; 제3자 실물 픽셀과 실제 사용자는 미관측. 자체 구현의 선택과 원전 시스템 규칙은 구분. UI 상세 분석은 [타입·표면](../../biz-ui-designer/references/type-surface-and-expressive-moments.md).

## 5. 전체 조합의 후속 기능 표본 검사 (2026-12-31)
`../examples/composition-scenes/test_matrix.py`로 브라우저 DOM에서 장면/문맥 변경을 묶어 실행, 4×4×2×2×2=128/128 조합 통과. 최저 표본 대비 8.016189: body 및 보이는 장면 button의 computed colors. 문서 너비, 장면 표시, 문맥 설정, DOM-triggered modal 열기/닫기 및 studio reset, 페이지 오류 검사. 기존 16 표본의 실제 키보드 조작 검사와 구별한다. 모든 조합의 실제 키보드/포커스/스크린리더, 미감·성능·모든 텍스트 대비·독립 조립자는 미검증. 원본 HTML 변경 없음.

## 6. 제품 의도에서 조립으로의 연결 (2026-12-31)
[Fieldnote](../../../docs/refactoring-plan-v3/pilots/fieldnote/README.md)는 제품 가설(개인 완성과 선택적 공유), 서비스의 실제 상태 계약, PRD 수용기준, creative의 두 표현 방향을 같은 HTML에서 연결한다. 공통 semantic role(ground/surface/ink/muted/accent/on/line)과 native form/button, 상태 구조는 유지하고 방향별 색·타입·기하학을 변경. 24 실제 Chromium 시나리오에서 같은 저장/확인/재시도·결과·공유 준비 계약이 유지되며 가로 overflow가 없다. 독립 조립자/패키지/API·전체 조합 접근성·성능·실제 이미지/한글 font 품질은 미검증. 이 사례의 토큰 구조는 단순 CSS 변수의 두 문맥 구현이지 다대다 팔레트/Resolver 전체 적합성의 증거가 아님.
실제 카탈로그는 scene/intent→역할과 상태/정책→recipe→유효 슬롯/조합→토큰·예외 순으로 읽게 하며, 원자 목록에서 무작위 조합을 해도 레이블·입력·상태·읽기 순서·책임이 깨지지 않도록 계약을 제공한다. 디자이너가 공통 부품의 표현 한계를 넘는 요구를 발견하면 기능/의미/접근성 계약을 보존하는 새 조합 또는 독립 부품을 후보로 둔다. 동일 값/모양이라는 이유만으로 역할 merge하지 않는다. 원래 scene 128 DOM 조합 검증과 이 24 사례는 독립 조립자 생산성·표현력의 성능 비교가 아니다.
