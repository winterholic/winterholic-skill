# 부분 실패와 일관성 계약
## 요구에서 보장으로
예: 사용자 기록의 read-your-writes, 단일 재고 불변식, 전역 순서, 지연 허용 read model은 서로 다른 계약. linearizability(실시간 순서를 존중하는 단일 연산 관점), serializability(트랜잭션의 직렬 실행 등가), causal consistency, eventual convergence를 구분. 둘 중 하나가 다른 모든 보장을 자동 포함한다고 가정하지 않는다. CAP의 partition 상황에서 강한 일관성과 모든 요청에 대한 가용성 사이 제한을 일반적인 latency/모든 장애 설명으로 확대하지 않는다.
## 실패 모델
프로세스 crash/restart, 지연/중복/순서 변경, 네트워크 단절, 디스크/전원, clock skew, 복제 지연, 실패 응답 뒤 commit 가능성. timeout은 관측의 한계이며 remote 결과는 조회/reconciliation 필요. lease expiry와 실제 작업 정지는 다름. stale owner의 write를 막으려면 저장소가 검증 가능한 epoch/fencing 또는 원자 조건을 강제할 후보. quorum의 의미는 특정 replication/consensus protocol과 실패 가정에 의존; 숫자만으로 보장을 증명하지 않는다.
## 비교
동일 키의 읽기/쓰기, 동시 갱신, partition 동안 허용하는 작업/거부, 복구 후 충돌 정책. 동기 replication은 latency/가용성 비용, 비동기 replication은 acknowledged write 손실/읽기 지연 가능성을 고려. [Kafka design](https://kafka.apache.org/design/)의 topic 내부 transaction 및 read_committed를 예로 보장 범위와 외부 DB/부수효과를 구분. exactly-once라는 단어 자체를 부정하지 말고 실제 관찰 단위를 명시.
## 검증
작은 상태 모델에 crash-before/after commit, 늦은 응답, duplicate, old leader, partition/rejoin을 주입하고 업무 불변식을 검사. 실제 protocol implementation/버전/설정의 failure test 필요. 모의 테스트와 운영 장애 복구 결과를 구분. 외부 시스템 무단 시험 금지.
