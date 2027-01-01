# OKR: 지표가 목표를 대체하지 않게 한다
2026-12-31 · 전문 판단
기존 Doerr/Google OKR·CFR 원전 앵커 유지(이번 전문 재열람 없음). O는 달성할 변화의 방향, KR은 그 변화의 증거. 법정/필수 deliverable은 완료 조건으로 명시할 수 있지만 활동 수를 outcome으로 위장하지 않는다.
## 설계
baseline, target, 방향, unit, denominator, 기간/owner/데이터, guardrail, 변경 사유. 예: '사용자가 도움 없이 기록을 완료' → 적격 과업 성공률 60→80%, 평균 대신 실패/도움 요청도 확인, 개인정보/오류 guardrail. 문서 10개 작성만으로 성공 처리 금지.
## 점수
상승 목표 (actual-baseline)/(target-baseline), 하락 목표도 같은 식으로 방향 일치. 60→80에 실제 70이면 0.5; 10→5에 실제 7이면 0.6. 목표=baseline이면 분모 0이므로 N/A. cap 또는 초과 달성 정책을 사전 정의. committed와 aspirational 의미·평가 기준 별도. 단일 점수를 성과급/개인 순위로 쓰면 목표 조작 유인.
## 충돌
지원 해결시간 단축과 재문의 증가, 광고 전환과 환불 증가처럼 guardrail 위반은 숫자 달성으로 상쇄하지 않는다. 전략/외부 환경 변경 시 변경 전/후 목표·사유·승인 기록. 정성 목표도 관찰 가능한 사례·독립 검토/판정 기준 설정. 실제 팀 성과 미검증.

## v3: 목표의 증거와 측정 계약
같은 KR에도 baseline, target, unit, population/time window와 data authority·maturity, 방향과 guardrail, owner 및 변경 이력이 필요. 증가/감소 목표의 raw progress=(actual−baseline)/(target−baseline), 음수나 1 초과도 의미가 있으며 cap/score 변환 규칙은 사전 선언. 예 10→5에 actual7=.6, actual11=−.2; baseline=target이면 이 식 N/A. 유지형 목표나 이진 의무, 학습 목표는 다른 관측 계약. `okr_score.py`는 raw progress와 명시적인 0..1 점수의 평균을 분리하고 결측/빈 항목을 N/A로 기록. 필수 KR 하나 실패와 다른 높은 점수의 상쇄를 허용하지 않는다. 예 결제 성공률 목표 1.0과 필수 데이터 무결성 0.9의 평균 .95도 약속 완료가 아님.
What Matters의 committed/aspirational 구별: 필수 약속은 달성해야 하며 위험 시 조기 escalation, aspirational은 탐색·도전의 진행과 학습을 별도 평가. 0.6~0.7이라는 수치가 목표의 질이나 개인 능력을 증명하지 않는다. 달성률 평균을 회사 성과/개인 보상에 기계적으로 연결하면 쉬운 목표·분모 조작·불리한 데이터 제외 유인. 지원시간 단축에 미해결 증가, 전환율 증가에 환불 증가 등 guardrail·분포와 실제 고객 결과를 독립 확인. 목표 수정은 이전 정의/데이터를 보존하고 실제 사업 변경/근거와 승인·기한을 기록. 성공한 결과의 기여를 인과로 단정하지 않음.
출처 https://www.whatmatters.com/okrs-explained/committed-and-aspirational-okrs 관련 본문 직접 확인(2027-01-02). [실행 사례](../../../docs/refactoring-plan-v3/pilots/leadership-finance-contracts/README.md)에서 방향·결측·범위·약속 미달 검증. 실제 조직 성과/원저작 전체 미검증.
