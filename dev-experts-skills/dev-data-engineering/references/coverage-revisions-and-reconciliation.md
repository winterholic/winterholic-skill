# 관측 범위·수정값·수신 정합의 설계
## 1. 수집 성공과 데이터 성공의 분리
공급원별 관측 가능한 시작/종료, 발행 일정/거래일/시간대, 수집 실행 주기와 원천 갱신 주기, revision 정책, 접근/보존 권리를 정의. expected keys는 단순 날짜의 연속이 아니라 공급원별 달력과 entity 생존 구간으로 생성. 미발표/휴장/적용 대상 아님, 아직 지연, 접근 불가, 실제 누락을 구분. 마지막 실행 성공, 수신 레코드 수, 관측 범위와 최신성, 실제 목적지 receipt는 별도.
관측 스키마 예: source/dataset/entity/observation_at/available_at/revision/ingested_at, payload hash, schema_version, origin. 실제 발표 시점과 관측 시점이 달라질 수 있다. 과거 분석은 당시 알 수 있었던 revision만 선택. timestamp가 불명확하면 추정하지 않고 표시.
## 2. watermark와 backfill
checkpoint(처리 위치), event-time watermark(진행에 대한 추정), 원천 확정 시각, 데이터 완전성은 서로 다르다. 늦은 데이터는 정정·재집계·quarantine 또는 정책상 제외를 구분. [Beam model](https://beam.apache.org/documentation/basics/) 및 [Programming Guide](https://beam.apache.org/documentation/programming-guide/)의 event/processing time, window, watermark/late data를 참고. runner와 trigger/allowed lateness가 실제 결과에 영향을 준다.
backfill은 범위 chunk·재시도 예산·rate limit·checkpoint·수신 idempotency 및 기존 실시간 작업과 경쟁 관리. 동일 revision/hash는 중복 제거; 동일 revision에 다른 hash는 충돌로 기록, 최신 revision의 순서가 보장되지 않으면 원전 정책 확인. 늦은 기존 revision이 최신 값을 덮지 않도록 한다. 전달 완료 receipt는 실제 저장 트랜잭션/정합과 연결하고 수신 확인 없는 HTTP 성공을 합격으로 처리하지 않는다.
## 3. 선택과 반례
append-only는 감사/재현에 유리하나 비용·개인정보 파기 요구가 있다. upsert current는 최신 조회가 간단하지만 당시 가용 데이터 이력을 잃을 수 있다. partition replacement는 일괄 snapshot 원천의 완전 범위를 확인한 경우에 적합; 부분 응답으로 전체 삭제 금지. 원본 중앙 소유와 수집기 stateless 운영이 요구된다면 수집기에 별도 영구 저장 강제 금지. 보존/재현/복구 책임을 명시.
## 4. 검증
합성 expected 1~5 중 3 누락, 2 수정, 중복 전달, 동일 revision 충돌, 늦은 과거 revision. 수신 실패 후 재개, 목적지 정합, 처리 위치/coverage 따로 검증. [공유 데이터 계약 fixture](../../../docs/refactoring-plan-v2/staging/examples/data_contract_fixtures.py)는 일부 순수/SQLite 계약만 실행한다. 실제 API/DB/분산 처리 검증은 별도.
