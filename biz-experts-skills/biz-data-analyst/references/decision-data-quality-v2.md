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

## v3: 집계 이전에 관측 단위를 결정
order header와 item/event/결제/환불은 1:N 또는 N:M. 한 주문 100에 상품 2개, 다른 주문 100에 상품 1개, 주문 200에 상품 1개: order total 400이 join 후 500, SUM(DISTINCT amount)는 서로 다른 100을 제거해 300. 실제 SQLite에서 source grain/EXISTS 합계 400으로 복원([W5-B1 실제 실행 사례](../../../docs/refactoring-plan-v3/pilots/product-decision-contracts/README.md)). 금액이 아닌 고유 주문 키로 중복 여부를 확인; 필요한 item attribution은 item 금액/할인 배분의 별도 계약. 실제 세금·환불·shipping과 취소/부분 환불 및 시점이 다르면 단순 합과 맞지 않을 수 있다.
데이터 원장: source의 authoritative key/변경 revision·status, event time/ingestion time, 삭제·late correction 및 timezone/기간, currency/FX 시점, gross/net 정의. 집계 전후 row/unique key 수와 unmatched 수, null/zero·unknown, source별 합계 및 차이의 이유. 데이터가 잘못되었을 때 행을 제거한 후 보고서의 분모/적격성 자체를 바꾸지 않도록 기록. 동일한 정의라도 가입/유료화/이탈의 시간 경계와 계정/사용자 단위가 다르면 다른 metric. 지표의 소수 자릿수는 관측 정밀도와 맞춘다.
인과 추정의 핵심은 반사실: 변화 전후 비교는 계절성, 유입 구성, 동시에 바뀐 제품·측정, 회귀 효과에 취약. 비교군을 선택해도 사전 추세·동시 외부 사건/간섭을 확인. 기술 통계의 변화 분해는 산술 기여이지 causal estimate 아님. 예시로 100→120, 10→12이면 Δrevenue 440 중 기준단가 기준 수량 200, 기준수량 기준 단가 200, 교차항40; 배분 방식에 따라 각 항은 달라짐. 추천 행동의 이득·비용·실패 위험과 추가 관측의 가치까지 보고. Microsoft Data Quality 본문 https://www.microsoft.com/en-us/research/articles/data-quality-fundamental-building-blocks-for-trustworthy-a-b-testing-analysis/ 2027-01-01 확인; SQL 사례는 본 저장소의 독자적 synthetic fixture, 실제 회사 자료 아님.
