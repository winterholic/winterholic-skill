# Wave 9 — DEV 아키텍처·API·데이터·분산
2026-12-31 · 기준 4b1733f4a49143ab33e982f88cf9de47406717a0
- d60a078: system-design, ddd, clean-architecture, msa, design-patterns, distributed-systems, event-driven, rest-api-design.
- aec7573: api-integration, postgres, redis, database-modeling, mongodb, search, messaging-queue, data-engineering.
- 이번: 실제 실행 fixture와 근거.
## 지식과 기존 교정
각 SKILL 기존 frontmatter 보존, 판단 reference 연결. 용량/지연/복구, aggregate와 DB invariant, 모놀리스/분리 및 경계 비용, 일관성·timeout 미확정 결과, outbox/inbox, HTTP 의미/호환, DB 격리/제약, Redis TTL/eviction 역할, 문서 원자성, 검색 평가/색인, 브로커 전달, 공급원 갱신과 coverage/revision. 고정 10배 설계, 분산 transaction 무조건 실패, exactly-once 무조건 불가, API 필드 추가 무조건 안전, Redis 모든 키 TTL 등 단정 완화.
## 근거
Fowler Monolith First/Trade-Offs/Don't start with a monolith, RFC 9110/9457, AWS outbox/retry, PostgreSQL isolation, Redis eviction/persistence, MongoDB data modeling/atomicity/transactions, Elastic refresh/alias, Apache Beam programming guide의 공개 검색 발췌 확인. 기존 책/참조 전문 전수 감사 및 실제 공개 사례 전체 구현 실행은 미수행.
## 검증
[실행 fixture](fixtures/wave9/README.md): Python unittest 5/5 실제 SQLite 실행 통과. rollback, 중복, 재시도, 제약, 누락, revision 충돌의 합성 입력을 실제 로컬 DB에서 검사. 단일 연결·순차 실행이므로 다중 writer·실제 broker·외부 효과·운영 PostgreSQL/Redis/MongoDB/Elastic/Beam·분산 장애·HTTP/SDK·부하 및 실제 architecture 비교는 NOT_RUN. 독립 A/B/C·holdout·설치 검증 미실행.
## 상태
기존 BIZ 52/52, DEV 32/92, 전체 84/254 초도 전문 지식 개정. 신규 후보 12/12 구현(수락 미완료). 다음 DEV 프론트·클라이언트·렌더링/사용자 경험과 테스트·품질 계열. 최종 품질 인증이 아님.
