# biz-graphic-designer — 원칙 & 출처 (검증판)

> SKILL.md 보강. 출처 2026-06-30/07-01 웹 검증. 1단계 참조. 실무 파일: `grid-type-color-spec.md`.

## 1. 정전 소스
- **Josef Müller-Brockmann, *Grid Systems in Graphic Design / Raster systeme für die visuelle Gestaltung*** — ✅ 확정: 이 책(독·영 이중언어판, ISBN 3721201450)의 **초판은 1981년 Niggli(Niederteufen)**. 흔히 인용되는 "1961"은 이 책이 아니라 그의 그리드 이론이 강연·축약 저작(*Gestaltungsprobleme des Grafikers*, 1961)으로 등장한 시점 — 책 *Grid Systems* 자체의 연도로 1961을 쓰면 오류. 스위스(국제 타이포그래피) 그리드. https://www.amazon.com/dp/3721201450
- **Jan Tschichold, *Die neue Typographie*(1928)** — 모더니즘 선언(비대칭·산세리프·기능적 위계). ⚠️ Tschichold가 후일 그 교조성을 철회 — "최종 입장"으로 인용 금지.
- **Robert Bringhurst, *The Elements of Typographic Style*(1992)** — measure/leading/모듈러 스케일; "45~75자/줄, 66 이상적." http://webtypography.net/2.1.2

## 2. 게슈탈트 (검증)
Wertheimer(+Köhler·Koffka, ~1923): 근접·유사·폐쇄·연속·전경/배경. "전체는 부분의 합과 다르다." 학술: https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144/

## 3. 매체별 제작 (교정)
- RGB/CMYK는 각각 여러 색공간·장치/출력 조건의 계열이다. 색역 포함 관계는 프로파일과 기재/잉크에 따라 달라진다. 화면의 일부 색은 특정 인쇄에서 재현 불가; 별색·색관리 및 교정으로 판단.
- **PPI(인쇄 크기 기준 유효 픽셀 밀도) vs DPI(장치 점 밀도)**. 웹의 72ppi 메타데이터는 실제 표시 해상도를 보장하지 않음 — 흔히 혼동.
- 인쇄 bleed/안전여백은 업체/재단·제본 사양 확인(3mm/3~5mm는 특정 관행의 출발점).

## 4. 위계·스위스 스타일
Helvetica(1957, Max Miedinger·Eduard Hoffmann; 원명 Neue Haas Grotesk, 1960 개명). Ernst Keller(취리히 공예학교, 1918~)=교육적 뿌리. 취리히(그리드+Helvetica) vs 바젤(Univers/Frutiger) 축.

## 5. 실무 사양 (실전 확장)
- **모듈러 스케일(음악 비율 기반)** ✅ 검증: Minor Second 1.067 · Major Second 1.125 · Minor Third 1.2 · **Major Third 1.25**(가장 흔함) · Perfect Fourth 1.333 · Perfect Fifth 1.5 · **Golden 1.618**. base(예: 16px)에 비율을 곱/나눠 조화로운 크기 세트를 생성. https://alistapart.com/article/more-meaningful-typography/ 상세는 `grid-type-color-spec.md`.
- **베이스라인 그리드·수직 리듬**: 행간을 기준 단위(예: 8px)의 배수로 정렬 → 요소가 공통 그리드에 앉아 "정돈된" 느낌. 8-point grid는 유용한 관행 중 하나이며 광학 보정·밀도·반응형 조건은 별도.
- **측정(measure)**: Bringhurst의 라틴 본문 조판 권고를 참고. 한글/CJK 및 화면·서체·독자별 실제 줄폭/리듬 검토. 너무 길면 다음 줄 찾기 어렵고, 너무 짧으면 리듬이 끊김.
- **행간(leading)**: 본문 행간 = 폰트 크기 × 1.4~1.6(웹 관행 line-height 1.5). 긴 줄일수록 행간 크게.

## 6. 그리드 유형 (실무)
- **Manuscript(단일 블록)**: 책 본문·장문.
- **Column(다단)**: 잡지·신문·웹. 웹은 **12컬럼**이 사실상 표준(2·3·4·6 분할 유연).
- **Modular(모듈)**: 갤러리·대시보드·카드 레이아웃(행+열 격자).
- **Baseline**: 수직 리듬 정렬.
- 구성요소: margin(외곽)·column(단)·gutter(단 사이 여백, 웹 관행 16~24px)·module.

## 7. 교정
Müller-Brockmann(Niggli, 1981). Tschichold(1928, 후일 철회). Bringhurst(1992). RGB/CMYK 색역은 프로파일별 관계. PPI≠DPI. 모듈러 스케일=음악 비율 유래(임의 숫자 아님).

## 8. 출처
- Müller-Brockmann(Niggli, 1981). · Tschichold(1928). · Bringhurst(1992). · A List Apart, "More Meaningful Typography." · 스위스 연방 문화 https://www.aboutswitzerland.eda.admin.ch/en/swiss-style-forever-the-story-of-a-graphic-design-tradition

## v3 출처 및 실물 확인
MoMA 1930/1937 Tschichold 컬렉션 본문과 이미지 직접 관찰, Adobe InDesign PDF export 옵션 관련 본문(색 변환·프로파일·Output Intent·폰트·오버프린트), IBM Type scale 관련 본문. `editorial-composition-and-production.md`에 관찰/해석/제작 조건을 분리 기록. 기존 저서 원문 전체·실제 인쇄 교정쇄는 미확인.
