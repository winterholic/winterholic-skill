# 타이포그래피·표면·조형의 전문 판단: 과업 안의 순간
2026-12-31 / W1-A. 이 문서는 `hierarchy-and-composition.md`의 구체화이며 공식 디자인시스템의 원리와 독자 설계 해석을 분리한다. 원문은 관련 본문을 열어 확인했으나 제3자 화면의 직접 픽셀/실제 제품 사용 관찰은 미수행.

## 1. Productive와 expressive를 스타일명이 아니라 과업의 순간으로 이해
Carbon Typography Style strategies(2026-09-29 갱신, 2026-12-31 관련 본문 열람)는 집중 작업과 탐색·읽기의 다른 리듬을 구분한다. 작업 중심에서는 제한된 시각 공간, 반복 조작, 비교·입력의 기준선을 우선하고, 읽기/탐색에서는 더 큰 타입, 서사·이미지, 페이지 사이 이동을 고려한다. 중요한 점은 제품 전체를 이분하는 것이 아니라 장면 안에서 역할을 혼합할 수 있다는 것. 사이트의 필터/가입·구성 도구는 집중 영역, 제품 홈/상단에서 사용자가 쉬거나 탐색하는 순간은 표현 영역이 될 수 있다.
전이: 타입 토큰을 단순 h1~h6 계단으로만 설계하지 않는다. 작업용 heading/body/label, 수치·표, 장문 읽기용 body/heading, 표현형 display를 역할 단위로 분리한다. 동일 컴포넌트/과업 영역 안에서는 대비의 의미가 안정적이어야 한다. 제품 전체를 큰 serif 제목으로 바꾸거나 모든 랜딩을 16px 제목으로 만드는 것은 모두 전이 실패.
실제 선택: 화면의 어느 순간에 사용자가 판단/조작/검토/학습/감상하는지, 비교해야 할 정보가 동시에 보이는지, 읽는 범위가 적절한지 판단. 제목이 큰 이유가 제품의 감성/서사인지, 우선순위인지, 단지 장식인지 구분. 작은 글씨에 많은 정보를 넣는 것보다 불필요한 정보·중복을 먼저 줄인다. 정보의 비교축을 깨지 않는 경우 밀도 변경을 허용. 유동 타입을 적용할 때 최소/최대와 중간 폭에서 줄바꿈, 한글/라틴/숫자 혼용·확대/글꼴 fallback 확인. CSS px와 실제 글리프 광학 크기는 다르다.

## 2. 표면은 구조를 표현하고 elevation은 깊이를 표현한다
Atlassian Elevation 공식 가이드의 역할 구분: 바닥과 오목한 배경, 기본 표면, 이동 가능하거나 강조되는 올라온 표면, 다른 UI 위에 오는 overlay. 색/그림자를 실제 의미와 쌍으로 선택. 다크모드에서는 그림자만으로 층위 구분이 약해져 표면 명도 차이도 사용한다. 투명한 중립 배경과 불투명한 오목 표면은 주위 배경에 따라 다르게 보일 수 있다. 같은 시각 깊이라고 CSS stacking order까지 같은 것이 아니다.
전이: (1) 영역에 독립 조작권이 있는가, (2) 다른 내용 위에 떠 있는가, (3) 동일 축에서 비교하는가, (4) 일시적으로 내용이 숨겨지는가를 먼저 분리. 표에 그림자를 반복하여 비교 관계를 분절하는 실패와, 선택 가능한 자산의 경계와 modal의 층위를 없애는 실패를 모두 찾는다. 편집기에서는 캔버스와 도구의 독립 영역이 필요하되 캔버스 외의 각 컨트롤에 불필요한 깊이를 부여하지 않는다. 스크롤 끝의 음영/선은 장식이 아닌 숨은 내용의 신호일 수 있다. 실제 stacking context/clip/포커스/배경 스크롤/키보드도 따로 검증. 색의 대비, 가독성, 제품의 조형 톤을 각 light/dark/강조 표면에서 확인.
Atlassian의 세부 token pair 제한은 해당 시스템 규칙이다. 타 시스템에 숫자/단계를 강제하지 않고 목적에 따른 깊이와 표면의 계약을 응용한다.

## 3. 색: 의미와 장식, 강도와 상태를 분리한다
Atlassian Color 가이드에서 property(배경·테두리·아이콘), role, emphasis, interaction state를 나누며 accent는 특정 상태 의미와 분리한다. 동일한 색을 가진 다른 역할이 미래에도 항상 함께 바뀌는 것은 아니다. 밝은 강조 표면의 전경은 기본 본문 색을 재사용할 수 있는지 실제 대비를 확인한다. 경고의 yellow처럼 범용 inverse foreground가 맞지 않는 사례도 있다.
전이: 기본 토큰/시맨틱 역할/문맥의 역할 후보/상태 조합으로 나눠 검증. 상품 카테고리의 포인트 색과 오류의 의미 색을 공유하더라도 상태를 잃지 않게 텍스트·형태·위치의 단서 제공. 다크모드의 색은 단순 반전으로 생성하지 않는다. 실제 주변 표면과 합성한 contrast, 포커스, disabled와 읽어야 하는 도움말, hover/pressed가 서로 구별되는지 본다. 얇은 글꼴의 이론상 대비 통과만으로 실제 읽기 편안함을 보장하지 않는다.

## 4. 독자 조립 표본의 비평
디자인시스템 스킬의 `../../biz-design-system/examples/composition-scenes/scenes.html`은 네 가지 작업 장면을 실제 브라우저에서 비교할 수 있도록 만든 독자 표본이다(정확한 경로는 아래 링크). 운영 화면: 연속 수치·행 정렬이 중심, catalog: 독립 자산과 동등한 선택, editorial: 큰 읽기 제목과 서사적 이미지, studio: 캔버스/도구의 범위. 같은 토큰과 button/dialog를 공유하지만 구조와 시각 표현을 다르게 한다. 독립 미감 평가/실사용을 하지 않은 구조적 실험이다. 데스크톱 합성 screenshot을 직접 확인하여 차이를 관찰. 한계: 상품 이미지는 단순 기하학 placeholder이며 실제 고품질 상품 탐색이 아님, 운영 데이터가 3개 행에 그쳐 대량 비교 검증 부족, studio 편집은 회전 1개뿐, 모바일에서 표 가로 스크롤 및 넓은 헤더는 후속 개선 대상. 공용 스타일도 component library의 실제 확장성/조립자 DX를 아직 증명하지 않는다.
[실물](../../biz-design-system/examples/composition-scenes/scenes.html) · [재현 검사](../../biz-design-system/examples/composition-scenes/test_scenes.py).
평가에서 구조·시각 언어 차이, 표본 조작/대비 통과와 실제 전문 디자이너 판단을 분리한다. 근접 반례: 운영 표의 각 행을 카드로 바꾸면서 정렬 기준선이 사라지거나, 에디토리얼의 serif 큰 제목을 모든 입력 패널에 적용. 반대로 전체를 평면 표로 만들면 자산의 독립 탐색과 서사 인상이 훼손될 수 있다. 같은 데이터/기능의 대안 실제 렌더와 독립 평가를 추가로 수행할 것.

## 5. 출처/접근
- Carbon Typography Style strategies, https://www.carbondesignsystem.com/building-blocks/foundations/typography/style-strategies (관련 본문, productive/expressive 및 혼합 사례 설명 직접 확인; 갱신일 2026-09-29).
- Atlassian Elevation https://atlassian.design/foundations/elevation/ (관련 본문: sunken/default/raised/overlay/overflow, dark mode, z-index 직접 확인).
- Atlassian Color https://atlassian.design/foundations/color/ (관련 본문: alpha, color role/emphasis/state, inverse 및 mode 직접 확인).
- W3C WCAG SC 1.4.3 https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (관련 설명 확인: 대비와 예외, anti-aliasing/얇은 글꼴; 전체 적합성 별도).
출처 확인일 2026-12-31. 원문과 자산의 재복제 없음. 직접 작품 픽셀/사용자 연구/독립 평가의 근거로 인용하지 않는다.
