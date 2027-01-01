# 성장 모델과 제품 가치
2026-12-31 · 판단 지식
## 활성화와 반복
가입/버튼 클릭 대신 사용자가 실제 가치를 경험한 사건을 후보로 정한다. 향후 유지와 상관이 있어도 원인이라고 단정하지 않는다. 예: 첫 기록 공유 사용자 유지율이 높아도 이미 열의가 높은 사용자가 공유했을 수 있다. 제품에서 실제 가치를 빠르게 전달하는 대안을 시험하고 결과/부작용을 함께 관측.
## 성장 루프
한 주기 신규 유입 N, 활성화 a, 활성 사용자당 자발적 초대 i, 수신자 전환 c라면 단순 다음 세대 유입 N×a×i×c. 가상 1000×0.4×0.5×0.2=40. 중복 수신자, 초대 수락 시간, 포화, 비활성, 유료 획득과 기존 사용자 재참여는 별도. K가 1보다 높더라도 시간/포화/비용이 없다는 뜻 아님. 개인정보/수신 동의/차단 및 강제 초대 방지.
| 문제 | 제품 개입 후보 | guardrail |
|---|---|---|
| 가치 도달 지연 | 첫 과업 예시/간소화 | 실제 작업 성공·오류 |
| 협업 확장 | 필요한 동료 공유 | 원치 않는 초대·스팸 |
| 유료 전환 | 지속 가치에 맞는 계획 안내 | 환불/이탈·가격 이해 |
| 반복 사용 감소 | 미완료/필요 시점의 복귀 경로 | 알림 피로·음소거 |
## 실험 설계
Microsoft Research SRM https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/ (검색 발췌): 실험 할당 불균형은 신뢰성 문제 신호. 제품 성장 실험은 할당·노출·분석 단위, 기간, 최소 효과, 주지표/guardrail과 중단 기준 고정. 사용자 간 공유 효과가 있는 경우 개인 randomization 간섭 고려. 전환이 늘어도 장기 유지·환불·지원 비용이 악화되면 재평가. 작은 표본에서는 효과 범위를 보고하고 반복 사용을 실제로 관찰. 합성 수치는 벤치마크 아님.

## v3: 흐름과 잔량의 성장 모델
신규 가입(flow), 활성 사용자(stock), 이탈/재활성(flow), 기간별 active/paid의 정의를 구별. A_t=A_(t-1)+new_active+reactivated−churned라는 보존식은 같은 활성 정의와 기간에서 성립한다. 이벤트 기반 월간 활성의 rolling window에서는 출입 기준이 달라질 수 있음. 누적 가입 증가가 월별 반복 가치 증가를 보장하지 않는다. 활성화 event는 목적을 완료한 행동의 후보이며 예: 첫 공유와 30일 유지의 상관은 이미 협업할 필요가 큰 사용자의 자기선택일 수 있다. 행동을 유도해도 실제 가치/유지에 변화가 없다면 이벤트를 목표로 오인한 것. 유입 채널/동기와 적격 대상, first value의 시간·정상 실패/재작업을 관찰.
loop에는 trigger, actor, value exchange, output이 다음 입력으로 이어지는 방식과 generation time. k=활성화×초대×전환 예시에서 중복 초대와 대상 포화, 지연, 수신거부·spamming, invitee의 제품 가치와 장기 retention을 함께 측정. k>1은 그 제한된 정의에서 다음 세대 규모가 커질 수 있다는 뜻이지 무한 지속/수익성 보장 아님. PLG의 PQL도 계정/사용자 권한·실제 구매 의도와 판매팀 접촉의 적절성, 동의와 이탈 및 증분 유료화로 검증. 
실험은 randomization unit과 분석 단위, 공유·팀 초대의 interference, eligibility의 사전 판정과 assignment/exposure/outcome의 분리. post-treatment 활성 고객만 추려 비교하면 변형이 구성 자체를 바꿀 수 있음. [W5-B1 실제 실행 사례](../../../docs/refactoring-plan-v3/pilots/product-decision-contracts/README.md)의 합성 100/100 배정→100/80 관측에서 p=.136인데 실제 20건 누락을 알고 있다. 통계적 경보 미발생이 안전을 증명하지 않음. 실험 기간/최소 검출 효과·sample size, 주요 지표/guardrail, 사전 종료 정책 및 여러 비교의 통제. Microsoft SRM/Data Quality 관련 공식 본문과 https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/ 검색 발췌 2027-01-01 확인. 실제 growth 실험 및 효과 미검증.
