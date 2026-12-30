# 부하 테스트: 시스템의 응답과 도착 모델을 분리
k6 Open and closed models S11(73–75행)는 closed model에서 응답이 느려지면 다음 iteration의 도착률도 낮아질 수 있음을 설명한다. 실제 사용자가 응답을 기다리는 폐쇄형 workload에는 closed model이 적합할 수 있다. 일정 외부 도착률/스파이크의 경우 그것만으로 포화를 평가하면 왜곡된다.

## 비교 설계
10명, think time 0, 10초 측정: 각 응답 1초면 최대 100완료, 2초면 50완료라는 이상적인 closed 모델. open 도착률 10/s는 10초 동안 예정된 100회지만 generator가 시작하지 못했거나 backlog/timeout이 발생할 수 있다. 실제 completion 수를 100으로 가정하지 않는다.
예정/시작/drop/완료/실패·대기와 응답 시간을 보고. generator의 CPU/connection/socket·memory 및 대상 dependency capacity를 따로 관측. workload mix·정답/업무 불변식·hotspot/대표 크기·cache·warmup·steady/soak·recovery/중단 조건을 합의한 허가된 환경에서 평가. p99 표본 수와 실패 포함 기준을 명시. 작은 환경에서의 상대 비교도 bottleneck이 달라지면 일반화할 수 없다.
## 실물
infra_contracts.py의 closed 100→50, open scheduled 100은 산술 검증만 수행. k6/Locust 실행, 동시 실제 요청 부하 및 capacity benchmark는 NOT_RUN. 무단 부하 생성은 하지 않음.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.

## 2차 실행 검증 (2026-12-30)
기존 open/closed 모델과 benchmark fixture 재실행. 성공 5/전체 6과 실패 1, 성공 latency 분위를 분리했고 mixed 조건·NaN·상태 오류를 거절했다. 실제 부하 발생 및 coordinated omission 교정·도착 지연 측정은 아직 아니다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
