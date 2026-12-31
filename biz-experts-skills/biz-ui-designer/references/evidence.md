# biz-ui-designer — 규칙 & 출처 (검증판)

> SKILL.md 보강. 출처 2026-06-30 웹 검증. 1단계 참조.

## 1. 위계 (Refactoring UI)
강조는 크기·굵기·명도·위치·색·간격의 조합. 정보와 행동의 범위별 위계를 구분한다. 단일 확정 단계에는 주 행동 하나가 유용할 수 있으나 반복 항목/동급 조작에는 적용하지 않는다. 약화는 읽어야 할 정보의 접근성 하한을 깨는 허가가 아니다. 적용 범위·반례는 `hierarchy-and-composition.md`. https://www.refactoringui.com/

## 2. 타이포·스케일
일관된 역할 스케일과 굵기. 2~3개 굵기는 간단한 UI의 출발점. 라틴 장문 조판의 본문 줄 길이 경험값 **45~75자(66 참고)**; 한글·표·짧은 라벨에는 자동 적용하지 않음 — Bringhurst *The Elements of Typographic Style*. http://webtypography.net/2.1.2

## 3. 색·대비 (WCAG, W3C 직접 확인)
- **1.4.3 텍스트 대비**(레벨 AA): 일반 ≥4.5:1, **큰 텍스트 ≥3:1**. 큰 텍스트 정의(W3C 1차) = **18pt(≈24px) 이상, 또는 14pt(≈18.66px) 볼드 이상**. https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
- **1.4.11 비텍스트 대비**: 컴포넌트/상태 식별 및 그래픽 의미에 필요한 시각 정보가 인접 색과 ≥3:1 (비활성/수정되지 않은 UA 등 예외). 장식 경계 전체의 강제 기준은 아님. https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html
- 대비 비율 반올림 금지(2.999는 3:1 미달).

## 4. 게슈탈트 (검증)
근접·유사·폐쇄·연속·전경/배경(Wertheimer, Köhler·Koffka, ~1923). "common region"은 Palmer(1992) 후대 추가. 학술: https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144/

## 5. 간격 시스템
8dp(Material) 등은 **표준이 아니라 관례**(Shopify Polaris는 4px 단위). 일관성이 핵심이지 특정 숫자가 법은 아님.

## 6. 터치 타깃 (근거 명확 — 헷갈림 교정)
- **WCAG 2.5.8 Target Size (Minimum) = 24×24 CSS px, 레벨 AA**(간격·등가·인라인·UA·필수 예외). https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- **WCAG 2.5.5 Target Size (Enhanced) = 44×44 CSS px, 레벨 AAA.** https://www.w3.org/WAI/WCAG21/Understanding/target-size.html
- **Apple HIG 최소 44×44 pt** https://developer.apple.com/design/tips/ · **Material 최소 48×48 dp** https://m3.material.io/foundations/designing/structure
- **교정**: "44px가 WCAG AA"는 오류 — 그건 AAA(2.5.5). AA 하한은 24px. Apple pt/Material dp와 WCAG CSS px는 동일 단위로 간주하지 않는다. 모바일 웹의 44~48 CSS px는 제품 맥락의 권장값으로 검토한다.

## 7. 교정 (미신·과장 제거)
- **황금비 미신**: 파르테논·인체미 주장은 근거 없음(Markowsky 1992). UI 비례 정당화에 황금비 인용 금지.
- **8pt 그리드는 표준 아님**(관례). **60-30-10 색 규칙**은 **권위 있는 1차 출처 없음(인테리어 디자인 관례)** — 웹 검증 결과 개인·publication 귀속 근거 발견 못함. "법칙"으로 인용 금지, 출발 가이드로만.

## 8. 실무 상세 레퍼런스 (신설)
- `references/type-color-scale.md` — 타입 스케일(모듈러 비율·px 스텝)·라인하이트·measure·WCAG 대비 실무표·색 시스템·상태색·8pt.
- `references/ui-checklist.md` — 시각 위계 5수단·타이포·색대비·간격/그리드·컴포넌트 상태 매트릭스·터치 타깃·깊이·종합 진단 순서(A~H 체크리스트).

## 출처
- Adam Wathan & Steve Schoger, *Refactoring UI*(2018). · Robert Bringhurst, *The Elements of Typographic Style*. · WCAG 2.1(W3C). · Material(8dp)·Apple HIG·IBM Carbon 토큰.

## v3 재확인 (2026-12-31)
WCAG 2.2 Understanding SC 1.4.3/1.4.11/1.4.1/1.4.10/2.5.8 관련 본문과 예외, GOV.UK Check answers(공개 HTML·설명), Carbon Data table 가이드를 확인. 실제 제3자 화면 픽셀/사용자 실험은 미수행. `hierarchy-and-composition.md`의 출처·관찰 범위 참조. Apple HIG 본문은 JS 요구로 이번 직접 확인 미수행; 기존 수치의 최신성은 별도 확인.
