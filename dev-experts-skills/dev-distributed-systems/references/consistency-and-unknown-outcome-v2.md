# 분산 시스템: 관측된 사실과 미확정 결과
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/)과 AWS [Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) 검색 발췌 확인. timeout은 서버 미실행/실패/성공 응답 손실을 구분하지 못한다.
## 계약
linearizability=실시간 순서를 포함한 단일 객체 관측 계약, serializability=transaction들의 순차 실행과 동등한 결과(실시간 순서는 별도), causal/session/read-your-writes와 eventual은 별도 의미. CAP은 partition 상황의 consistency/availability 정의에 관한 제한이지 평시 전체 성능의 이분법 아님. 복제본의 freshness는 동기/비동기·읽기 설정에 따르며 항상 stale은 아니다.
## 권위와 회복
leader/term/epoch·quorum·commit index의 의미를 이해하고 구현은 검증된 DB/합의 시스템 사용. 단순 majority 숫자로 모든 split-brain이 해결되지는 않음. 이전 writer를 fencing하고 failover 시 RPO/미복제 기록 처리·재조정. wall clock은 순서 증명 아님; timeout에는 monotonic clock, 업무 순서는 버전/로그/명시적 인과.
## 전달과 효과
브로커 또는 transaction 범위의 exactly-once 보장과 외부 업무 효과를 구분. at-least-once에서는 동일 operation/event ID·payload identity·원자적 dedup/결과 저장. retry budget·backpressure·outbox. 보상은 과거 사실 취소가 아닌 별도 작업. fixture는 로컬 SQLite의 commit/duplicate/retry만 검증하며 실제 합의·partition·브로커 테스트는 NOT_RUN.
