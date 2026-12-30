# MSA는 배포 경계의 경제적 선택이다
2026-12-31 · 전문 판단
Fowler [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html), [Trade-offs](https://martinfowler.com/articles/microservice-trade-offs.html), [Don't start with a monolith](https://martinfowler.com/articles/dont-start-monolith.html) 검색 발췌: 초기 단순성의 이점과 익숙한 도메인/독립 팀의 예외를 함께 검토.
## 분리 후보
독립 변경/배포 빈도, 장애 격리, 부하 특성, 데이터 소유권·규제, 팀 ownership. 호출량·동기 의존 graph·교차 transaction의 비율, on-call/CI/CD/관측 비용 비교. 서비스 수가 많아도 항상 함께 배포하면 분산 모놀리스. 공유 DB는 즉시 금지보다 명시적 소유권/쓰기도메인과 단계적 분리 계약.
## 일관성
단일 DB transaction이 필요한 강한 불변식은 같은 경계 후보. 분산 transaction도 적절한 인프라와 요구에서 정당할 수 있으나 가용성/latency/운영 비용 명시. saga는 중간 상태와 보상이며 일반 rollback 아님. 고객이 관측하는 pending/failure/reconciliation 설계.
## migration
strangler/branch by abstraction, 단일 쓰기 권위, backfill→변경 따라잡기→동등성 비교→traffic switch→관측→구 버전 정리. 양방향 쓰기는 충돌/부분 실패를 명시하지 않으면 금지. rollback이 데이터 형식/계약 변경 이후 가능한지 별도 확인. 작은 동등 기능 비교에서 배포·변경·복구의 실제 비용 측정; 본 wave는 실제 서비스 분리 미실행.
