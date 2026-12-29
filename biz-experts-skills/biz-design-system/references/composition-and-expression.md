# 표현 다양성과 조립성을 갖춘 디자인 시스템

2026-12-29 · token-naming.md 및 ds-playbook.md의 토큰/거버넌스에 대한 고급 판단 보강. 이 문서의 예시는 자체 설계 예제이며 DTCG에서 요구하는 색 개수/계층 의무를 주장하지 않는다.

## 1. 규격과 디자인 언어를 분리

디자인 시스템은 공통 제약과 표현 언어의 재사용이다. 일관성은 모든 화면이 같은 모습이라는 뜻이 아니다. 토큰은 역할과 값, 컴포넌트는 상호작용/상태 계약, 조합 문법은 어떤 맥락에서 어떤 부품을 선택하고 묶는지, 레시피는 검증 가능한 시작점. 아토믹 분류는 가능한 분류법 중 하나. 작은 시스템에서 과도한 계층이나 모든 CSS 값 토큰화는 비용을 높인다.

| 층 | 역할 | 예시 | 변경 경계 |
|---|---|---|---|
| 원시 팔레트/스케일 | 사용할 수 있는 값과 관계 | neutral/indigo/amber의 명도 스케일, spacing/type | 테마/브랜드의 재료, 소비 계약으로 노출하지 않을 수 있음 |
| 의미 토큰 | 화면에서의 의도/기능 | text.primary, surface.raised, action.primary, status.warning | 테마별 값은 바뀌되 의미 보존 |
| 컴포넌트 토큰 | 독립 조정이 필요한 구성 요소 역할 | button.primary.bg, field.focus.ring | 필요한 경우만 별도; 시맨틱을 그대로 사용하는 편이 충분할 때도 있음 |
| 레이아웃/레시피 | 조합 맥락 및 허용 구조 | dense list, editorial hero, form section, dashboard | 선택 가이드, 실제 예시, 반례 |

DTCG Format Module 2025.10은 교환 포맷 및 alias/group 규칙이지 이 세 계층 또는 색 개수를 강제하는 디자인 철학이 아니다. 그룹 이름만으로 토큰 목적/타입을 추론하지 않는다. $value 객체와 자식 토큰 그룹을 혼합하면 안 된다. [DTCG CG final format](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) (2026-12-29 부분 열람; W3C Community Group 보고서, W3C Recommendation과 구분).

## 2. 메인·지원 팔레트: 개수가 아닌 관계

사용자가 원하는 메인 팔레트가 2~6색이고 다양한 지원색을 선택하는 시스템이라면 그 요구를 그대로 모델링한다. 2~6은 프로젝트 요구의 예시이며 모든 디자인 시스템의 표준이 아니다. 색은 메인/서브 숫자를 같게 맞추지 않는다. 메인 색은 제품 정체성/주요 표현의 재료, 지원색은 중립 표면·배경·톤 변화·보조 강조·데이터/상태 등 역할의 재료. 각 메인 색의 명도/채도 범위와 함께 사용할 지원색 후보를 제시하고, 실제 배치에서 검증.

예시(자체 제작, 대비는 실물에서 확인):
- 업무형: 주요 indigo/teal, neutral 6단계, 상태 warning/error/success, 데이터 4계열. 대부분의 표면은 중립색이고 action과 상태 의미가 분리된다.
- 편집형: deep forest/cream/rust, 보조 olive/slate/soft sand 등, 이미지와 제목에 표현 색을 사용하되 본문/링크 대비 확보.
- 상점형: deep navy/ochre/ivory, neutral/상태/프로모션 톤. 상품 이미지가 주인공이며 결제 액션과 경고 색을 혼용하지 않는다.
같은 원시 팔레트로 테마를 만들 수 있고 서로 다른 원시 팔레트가 동일한 의미 토큰 계약을 공유할 수도 있다. 색이 많다고 다 사용해야 하지 않는다. 한 화면에 어떤 메인/지원 색이 등장하고 왜인지 설명.

## 3. 컴포넌트 조합 문법

선택 순서(권장, 상황에 따라 생략): 사용 과업/정보/상태→콘텐츠 구조→표현 문법/밀도→기본 부품 및 슬롯→의미 토큰→실제 렌더/검증. 스타일을 먼저 무작정 고르지 않는다.

| 조합 | 목적/부품 | 허용 변형 | 피할 조합 |
|---|---|---|---|
| 반복 데이터 작업 | toolbar + filter + table/list + inline status + detail | compact/cozy, 열 숨김/스크롤, sticky header(필요 시) | 모든 셀 카드, 같은 기능 중복, 데이터 손실 |
| 감성적 소개 | hero + media + editorial section + CTA | 이미지/타이포 중심, 비대칭, 서사 리듬 | 관리 대시보드 레이아웃 복제, 과잉 CTA |
| 다단계 입력 | step/task navigation + field group + error + summary | 인라인/페이지 분기, 조건부 입력 | 중복된 레이어/모달, 입력값 손실 |
| 선택 가능한 항목 | card/list item + selection/action slot + status | 독립 항목이면 카드, 빠른 비교면 list | 카드 안 카드로 같은 그룹 중복 |
| 작업 공간 | navigation + work area + inspector + feedback | panel/drawer, keyboard, responsive | 핵심 캔버스를 보조 패널이 가림 |

슬롯은 구성 가능성을 제공하되 필수 접근성 이름/상태/포커스/상호작용을 깨지 못하게 한다. variant는 역할·규모·강조·상태를 별도 축으로 구분; 모든 조합이 유효하지 않다면 허용/비허용 조합과 이유를 표기. 컴포넌트 추가보다 기존 조합이 충분한지 확인. density는 padding만 줄이는 옵션이 아니라 타이포·행 높이·정보 노출·포인터/터치·사용성의 정책이다.

## 4. 에이전트 조립 가이드와 사람용 시작점

에이전트는 목표/매체/콘텐츠 구조별 추천 후보, 선택 이유와 반례, 실제 결과물 링크를 먼저 본다. 특정 레시피가 항상 최고인 것처럼 강제하지 않는다. 사람도 기본 조립이 가능하게 자주 쓰는 소수 레시피에 실제 예제, required slots, 변경 가능 범위, 접근성/반응형/오류 상태, 토큰 매핑, 나쁜 조합과 검증 방법을 제공. 조립 비용은 작업 시간·선택 오류·임의 CSS override·재작업으로 관찰. 사용자가 원하면 전문 에이전트 없이도 기본 조립이 가능해야 한다.

## 5. 실물 및 검증

[공유 비교 fixture](../../biz-ui-designer/examples/surface-and-density-lab.html): 같은 시맨틱 토큰으로 업무 표와 개별 카드의 다른 조합을 구현하고, theme 전환에서 값만 달라지며 데이터/기능/의미가 유지되는지 확인. 교육용 비교물이며 전체 DS의 완성이나 사람/에이전트 조립 효율을 입증하지 않는다.
[Carbon typography strategies](https://www.carbondesignsystem.com/building-blocks/foundations/typography/style-strategies)와 [Carbon color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview)는 역할 기반 테마 및 생산/표현 맥락을 조사할 실제 시스템 예. 공식 시스템도 다른 프로젝트에 일대일로 복제하지 않는다.

검증: 토큰 alias/타입/누락/순환·테마별 대비/상태·실제 컴포넌트의 의미 및 시맨틱 DOM·키보드·반응형, 같은 부품으로 서로 다른 목적의 실제 화면 조립, 원시값/override가 필요한 이유와 비용, 독립 작업자가 가이드만으로 기본 화면 조립하는지. 정적 lint 통과와 조립/미감/사용성의 실효성은 별개. 기존 디자인의 인상과 사용자 선호를 보존하며 운영/마이그레이션 계약을 따른다.
