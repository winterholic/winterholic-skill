# 구조의 진화와 실패 비용
설계의 시작은 목적/핵심 흐름/데이터 소유·위험과 수치 가정이다. 트래픽/저장/latency/SLO뿐 아니라 오프라인/정합·권한·배포·팀/운영 능력·제품의 미적 품질·지원 환경을 적는다. 용량 수치의 peak/average·분포·일별/계절·실측 vs 가정을 구분.
| 선택 | 이점 | 반례/비용 |
|---|---|---|
| modular monolith | 단순 배포/transaction | 독립 장애/확장 요구가 강하면 제약 |
| service split | 분리 배포/소유/실패 격리 | 네트워크·일관성·관측·운영 비용 |
| async queue | 흡수·느슨한 결합 | stale 상태·중복·backpressure·복구 |
| local runtime | privacy/offline/latency 후보 | 실제 기기 자원·호환·배포 |
변경 축마다 ADR: 목표·대안·비용·불변식·실패 모드·관측·전환/롤백. 검증 fixture에서 부분 실패, 재시도/중복, 용량 포화, rollback 이후 schema/데이터 호환. 고정 10x 대비 대신 명시적 임계값과 증거(트래픽/팀/복구 비용)로 다음 단계 진입. [SRE Reliable Product Launches](https://sre.google/sre-book/reliable-product-launches/)의 실제 launch 위험에 맞춘 원칙 일부 확인. diagram/수치만으로 운영 가능한 설계라고 판정하지 않는다.
