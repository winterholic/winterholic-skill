# 제약 하의 제품 의사결정
2026-12-29 · prioritization-playbook 보강.
## 1. 먼저 점수 비교가 가능한 후보인지 판단
필수 안전/법적 의무·데이터 정합·핵심 기능 차단·선행 의존과 선택 가능한 신규 가치 기능을 구분. 필수 차단을 RICE로 상쇄하지 않는다. RICE는 비교 가능한 프로젝트의 reach×impact×confidence/effort 추정 도구. 같은 기간·대상·목표·단위를 정하고 불확실성을 구간으로 계산. confidence 수치는 확률 모델의 검증된 값이 아니라 추정의 근거 강도를 나타내는 휴리스틱.
[Intercom RICE 원문](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers): 네 요소 및 의존/필수 기능에 따른 순위 예외를 설명(부분 확인). [Shape Up Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03), [Betting Table](https://basecamp.com/shapeup/2.2-chapter-08): 투자 시간 한도와 범위 조절의 다른 방식. 특정 6주 주기를 모든 팀에 강제하지 않는다.
## 2. 목표와 품질을 보존하는 선택
가상의 2주 작업 예산: A 신규 기능 reach 1000×impact 1×confidence .5/effort 5=100; B 결함 수정 reach 200×impact 3×confidence .8/effort 2=240; C 차단 데이터 손실 수정은 점수 경쟁 대상 아님. A의 effort 2~8이면 250~62.5로 순위가 흔들린다. 비교 수치는 합성. 데이터가 부족하면 작은 실험/범위 확인을 먼저 선택. 심각도·의존성·되돌리기 비용·장기 운영 비용 및 제품 정체성에 미치는 영향을 함께 판단.
## 3. 실행 계약
탐색/구축/출시/운영 의무를 구분하고 목표·예산·비범위·품질 하한·검증·중단 조건·확정 일정/외부 약속을 명시. 범위는 줄여도 안전·데이터·사용자의 핵심 가치를 자의적으로 줄이지 않는다. 진행률이나 PR 수 대신 실제 사용자 흐름 및 증거 수준 보고. 단기 전환과 장기 신뢰/재방문 등 가드레일 함께 평가. 실제 사용자 측정 전 성과 보장 금지.
