# 분산 시스템: 관측된 사실과 미확정 결과
2026-12-31 · 전문 판단
RFC [9110](https://www.rfc-editor.org/info/rfc9110/)과 AWS [Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) 검색 발췌 확인. timeout은 서버 미실행/실패/성공 응답 손실을 구분하지 못한다.
## 계약
linearizability=실시간 순서를 포함한 단일 객체 관측 계약, serializability=transaction들의 순차 실행과 동등한 결과(실시간 순서는 별도), causal/session/read-your-writes와 eventual은 별도 의미. CAP은 partition 상황의 consistency/availability 정의에 관한 제한이지 평시 전체 성능의 이분법 아님. 복제본의 freshness는 동기/비동기·읽기 설정에 따르며 항상 stale은 아니다.
## 권위와 회복
leader/term/epoch·quorum·commit index의 의미를 이해하고 구현은 검증된 DB/합의 시스템 사용. 단순 majority 숫자로 모든 split-brain이 해결되지는 않음. 이전 writer를 fencing하고 failover 시 RPO/미복제 기록 처리·재조정. wall clock은 순서 증명 아님; timeout에는 monotonic clock, 업무 순서는 버전/로그/명시적 인과.
## 전달과 효과
브로커 또는 transaction 범위의 exactly-once 보장과 외부 업무 효과를 구분. at-least-once에서는 동일 operation/event ID·payload identity·원자적 dedup/결과 저장. retry budget·backpressure·outbox. 보상은 과거 사실 취소가 아닌 별도 작업. fixture는 로컬 SQLite의 commit/duplicate/retry만 검증하며 실제 합의·partition·브로커 테스트는 NOT_RUN.

## v3: 결과를 모르는 상태에서 안전하게 복구
요청 전송 실패, 서버의 실제 미적용, 업무 거절, commit 뒤 response 손실, client timeout 뒤 늦은 commit은 서로 다른 상태다. timeout을 실패/취소 완료로 간주하지 않는다. RFC 9110 §9.2.2의 idempotent method는 동일 요청을 반복했을 때 의도한 서버 효과의 의미이며 응답 바이트 동일·로그 한 번·모든 부수효과 한 번이라는 뜻이 아님. non-idempotent 요청은 실제 멱등 의미나 원요청 미적용의 신뢰 가능한 판별 없이 자동 재시도하지 않는다.
AWS 사례는 client token으로 동일 의도를 표현하고 이전 parameter와 충돌하는 요청을 거절한다. key scope는 caller/tenant/operation과 정규화한 intent, 만료/보존(가장 늦게 도착할 retry·업무 수명) 및 이전 결과의 의미를 정의. 동일 payload만으로 다른 정상 요청을 dedup할 수 있음. token을 먼저 쓰고 업무 변경이 실패하거나 업무 변경 후 token 기록이 실패하면 둘이 갈라진다. 가능한 경우 동일 transaction으로 claim/receipt와 효과를 묶고 동시 key 경쟁의 DB 제약 및 관측 응답 계약 검증. key가 없는 외부 서비스는 자동 exactly-once를 약속하지 않는다.
## v3: 내구성의 두 경계
producer 업무 state와 outbox record → relay의 publish → broker/transport → consumer inbox+업무 효과 → acknowledgement. publish 후 producer sent 표시 전 장애가 나면 재전송 가능. consumer commit 전 장애면 효과/inbox가 함께 rollback되어야 하고 commit 후 ack 손실이면 재전송이 동일 효과를 다시 만들지 않도록 한다. inbox를 먼저 독립 commit하면 효과 유실, 효과를 먼저 독립 commit하면 중복 위험. event ID와 producer namespace·payload/version, 순서/역전, retention·재처리/백필·DLQ를 설계. 같은 key 다른 payload는 조용히 버리지 않는다. aggregate version gap은 snapshot/재조회/보류 등 계약에 따라 처리. 외부 메일/결제와 DB 효과를 묶을 수 없는 경우 외부 provider 멱등성·조회·reconciliation/미확정 상태가 필요. outbox만으로 전달 완료나 무손실을 보장하지 않는다.
## v3: 권위·합의·복구의 비용
선출된 leader의 이전 writer가 실제 storage/외부 효과를 실행하지 못하게 하는 fencing을 함께 설계. epoch는 소비 자원이 stale token을 거절해야 효과가 있다. quorum/majority만으로 서로 다른 epoch의 안전성을 얻는 것은 아님. 일관성 모델과 partition의 정의, 실제 장애의 범위·RPO/RTO·복구 후 데이터 병합 정책을 분리. CAP의 A는 단순히 빠른 응답/오래된 데이터 제공이라는 제품 SLO가 아니고 C도 일반적 정확성 전체가 아니다. timeout과 물리 시계만으로 죽음·순서를 확정할 수 없음. bounded retry, deadline, backoff/jitter, retry ownership, admission 및 관측 가능한 미확정 결과를 연결. 합의나 replicated log가 모든 사용 사례의 필수는 아니며 검증된 라이브러리/DB와 실제 배포 가정을 확인.
## 실제 재현 및 한계
[W3-C 실물](../../../docs/refactoring-plan-v3/pilots/distributed-sdk-contracts/README.md): 두 SQLite 파일, 소비 효과 commit 뒤 ACK 유실을 예외로 주입, 다음 relay에서 새 연결을 열어 durable inbox로 dedup, projection 합계 3 그대로, outbox sent=1; consumer commit 전 failure 시 inbox/effect 동시 rollback. 실제 네트워크 partition, process crash, broker, replica, concurrent relay, ordering, TTL, fencing/consensus 또는 처리량 검증 아님. 원전: https://www.rfc-editor.org/rfc/rfc9110.html §9.2.2, https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/ 관련 parameter mismatch/late arrival, https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (현재 Builder Center redirect) 관련 본문 2027-01-01 확인. 기존 CAP/FLP/합의 원 논문 전체 미재검토.
