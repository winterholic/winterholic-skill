# 분석의 무결성: 질문부터 계산까지
2026-12-31 · 판단 지식
Microsoft Research Data Quality https://www.microsoft.com/en-us/research/articles/data-quality-fundamental-building-blocks-for-trustworthy-a-b-testing-analysis/ (검색 발췌 확인): 결측, 잘못된 segment, 할당 불일치는 신뢰성에 영향을 준다. 일반 분석에도 grain/결측/조인/정의 검증을 적용하는 것은 이 자료의 응용 해석.
## 데이터 품질 계약
결정과 action threshold를 먼저 정한다. 원본·관측 기간/갱신 시각, row grain/PK, 단위/통화, 결측·중복, join cardinality, filter, timezone, 데이터 변경/late events, 분자·분모 및 reconciliation. 0과 null, 추정과 실측, 매출과 수금/환불 구분. 집계 전후 행 수·고유키·합계와 제외 근거를 확인.
## 합성 join 오류
주문 A 100(상품 2개), B 200(상품 1개). 주문 테이블을 item으로 join하면 A 금액이 2번 합산되어 400, 실제 300. 매출은 order grain에서 합산하거나 item 단위 금액의 정의를 사용한다. DISTINCT amount는 금액이 같은 별도 주문을 날릴 수 있어 정답이 아니다.
## 변화 분해
매출=수량×단가라는 정의가 성립할 때 기준 q0,p0에서 q1,p1 변화: Δq×p0 + q0×Δp + Δq×Δp. 상호작용을 표시하거나 명시적 분해 규칙으로 배분. 예 q0=100,p0=10,q1=120,p1=12: +200+200+40=440. 실제 할인/반품/제품 mix/환율은 정의에 포함. 단순 분해는 인과 attribution이 아니다.
## 불확실성과 전달
기술 통계와 causal estimate 구분. 대안 가설, 민감도·신뢰구간 또는 한계, 세그먼트/분모 구성, 관측되지 않은 집단. KPI는 owner/refresh/기준/경고와 다음 행동을 명시. 누적 총량도 용량·매출·재고 같은 의사결정에는 유용할 수 있다. 자료 누락을 숨겨 권고하지 않는다. 실제 사업 데이터 미검증.
