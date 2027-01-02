# 데이터 수집 성공은 실제 원장의 정합성이다
2026-12-31 · 전문 판단
Apache Beam [Programming Guide](https://beam.apache.org/documentation/programming-guide/) 공식 검색 발췌: event time window와 watermark/late data·trigger의 구분. watermark는 모든 과거 이벤트가 반드시 도착했다는 증명이 아니다.
## 계약
source/dataset/version, entity/event key·grain, event/observed/ingested time, revision, unit/timezone, 기대 관측 일정과 공급원 갱신 시점, 권위 저장소와 전달 책임. 실행 성공과 공급원 유효 응답, 수집 건수와 target durable commit·조회 검증을 분리. 수집기가 저장 권위를 가정하지 않는다. 원본 보존은 라이선스·개인정보·저장 정책 안에서 목적에 맞춰 적용.
## 범위와 백필
공급원 가능한 역사 범위·pagination/rate 정책, 기대 키/시간창(휴장·휴일·갱신 지연 포함), 관측/확정 누락/아직 미성숙/해당 없음 구분. 예: 기대 1~5일, 실제 1/2/4/5면 3일 누락; 5일 watermark만으로 coverage 통과 금지. late revision은 source revision/내용 비교, stale backfill이 최신 값을 덮지 않도록 조건부 갱신. 동일 key/동일 revision/상이한 내용은 충돌 기록.
## 전달·검증
checkpoint는 target commit 확인 이후 또는 재전송 가능한 durable 상태와 연결. 중복 upsert·부분 실패·재수집·원장 count/hash/key reconciliation, 관측되지 않은 전체 범위의 불확실성. 실제 백필 및 운영 source/target 연결은 NOT_RUN. 자체 SQLite fixture에서 coverage gap·revision·중복/rollback을 검사.

## v3 판단 — 실행 성공, 전달 완료, 관측 완전성
[Apache Beam programming guide](https://beam.apache.org/documentation/programming-guide/)의 event time/watermark/late data 계약을 참고. batch cursor와 event-time watermark는 개념이 다르고, 어느 것도 모든 기대 업무 키의 수신 증명이 아니다. 운영 원장은 (source, entity, interval, observation time)의 기대 집합과 확보 집합을 대조하고 공급원 갱신 지연/휴일/장애를 분리한다. 기대 1~5, 확보 1/3/4, 확정 가능 1~4라면 2는 재수집 후보, 5는 아직 미성숙. 수집 성공률만 보고 누락을 덮지 않는다.
Backfill은 원본 revision 우선순위가 있어야 한다. 새 revision 2를 저장한 뒤 revision 1의 과거 재수집이 도착하면 최신 값을 덮지 않는다. 같은 revision의 다른 payload는 정정 정보가 아니라 충돌 가능성이므로 격리하고 공급원 계약을 확인. checkpoint는 target durable commit 확인 이후 전진하며, 응답 유실 시 재전송/조회 검증이 가능해야 한다. 원본 저장 위치와 보존 기간은 권위 저장소/권리 정책에 따름.
공용 probe: revision 역순·동일·충돌, outbox 원자성, 관측 누락과 미성숙 구분. SQLite 단일 연결과 합성 일정의 관찰일 뿐 실제 provider·Beam·백필 운영은 미검증.

## W7 정합성 교정
행수 일치는 멱등 검증의 필요 후보이지 충분조건 아님: SQLite에서 id=1,value=10 한 행을 재실행 UPDATE value=value+10 하면 1행 그대로지만 내용은 20. 같은 입력 revision과 변환 버전에서 key 집합·중복·값 및 tombstone·partition coverage·watermark·durable receipt를 비교하고 실패/재실행/동시성 경계별 확인.
