# 데이터 수집 성공은 실제 원장의 정합성이다
2026-12-31 · 전문 판단
Apache Beam [Programming Guide](https://beam.apache.org/documentation/programming-guide/) 공식 검색 발췌: event time window와 watermark/late data·trigger의 구분. watermark는 모든 과거 이벤트가 반드시 도착했다는 증명이 아니다.
## 계약
source/dataset/version, entity/event key·grain, event/observed/ingested time, revision, unit/timezone, 기대 관측 일정과 공급원 갱신 시점, 권위 저장소와 전달 책임. 실행 성공과 공급원 유효 응답, 수집 건수와 target durable commit·조회 검증을 분리. 수집기가 저장 권위를 가정하지 않는다. 원본 보존은 라이선스·개인정보·저장 정책 안에서 목적에 맞춰 적용.
## 범위와 백필
공급원 가능한 역사 범위·pagination/rate 정책, 기대 키/시간창(휴장·휴일·갱신 지연 포함), 관측/확정 누락/아직 미성숙/해당 없음 구분. 예: 기대 1~5일, 실제 1/2/4/5면 3일 누락; 5일 watermark만으로 coverage 통과 금지. late revision은 source revision/내용 비교, stale backfill이 최신 값을 덮지 않도록 조건부 갱신. 동일 key/동일 revision/상이한 내용은 충돌 기록.
## 전달·검증
checkpoint는 target commit 확인 이후 또는 재전송 가능한 durable 상태와 연결. 중복 upsert·부분 실패·재수집·원장 count/hash/key reconciliation, 관측되지 않은 전체 범위의 불확실성. 실제 백필 및 운영 source/target 연결은 NOT_RUN. 자체 SQLite fixture에서 coverage gap·revision·중복/rollback을 검사.
