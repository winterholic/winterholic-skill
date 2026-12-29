# 서비스 분리의 경제성과 안전한 추출

Fowler Monolith First(S03, 74–86, 100–108행)는 관찰한 사례와 초기 경계의 불확실성을 근거로 모놀리스 우선을 권고하지만 증거가 제한적이고 반대 의견·굵은 서비스로 시작하는 선택도 명시한다. 경험적 조언이지 분리의 보편 법칙이 아니다. 경계가 이미 알려진 대체 시스템이나 독립 운영 요구가 강하면 초기 분리의 가치가 있다.

## 네 결정은 독립이다
모듈 분리(코드 의존), 프로세스 분리(실행 자원), 배포 분리(릴리스), 데이터 소유권 분리(쓰기/스키마 책임)를 동일시하지 않는다. 예: CPU 집약 배치가 사용자 응답을 방해하면 worker process 분리로 충분할 수 있다. 실제 장애 전파 차단에는 공유 DB·queue·connection pool 등 남은 결합도 검토한다.
동기 체인의 길이만으로 가용성을 확정하지 않는다. 독립적인 필수 의존성 3개가 각각 가용성 99.9%라면 단순 곱은 약 99.7%지만 공통 장애·캐시·degraded mode·재시도에 따라 실제 사용자의 성공률이 달라진다.

## 추출 설계: writer부터 명확히
1. 기존 경계의 읽기/쓰기·transaction·의존 방향 및 호출 빈도를 관찰.
2. 작은 후보의 API/이벤트 계약과 실패·timeout·version을 정하고 기존 모듈에서 경계를 먼저 검증.
3. 새 구현은 shadow read 또는 side-effect-free 계산으로 비교. dual write를 단순 복제로 취급하지 않는다.
4. 새 writer의 소유권 전환, 이전 버전 혼재·backfill·catch-up, 전환 중 처리된 변경의 보존, rollback 시 역호환성을 검증.
5. 구 구현 제거 기준(트래픽/호출 경로·비동기 backlog·데이터/복구)을 명시.
공유 architecture_evolution.py는 shadow 계산과 local outbox transaction의 일부 계약만 예시한다. 실제 서비스 split/네트워크 부하/팀 생산성/복구는 미검증. 분리하지 않는 선택도 명시적으로 비교한다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.
