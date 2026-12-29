# 복원 증거와 실패 도메인
## 손실 정의
RPO는 허용 데이터 손실 시간/범위, RTO는 복구에 허용되는 시간. 마지막 backup timestamp만으로 실제 복원 가능한 시점을 확정하지 않는다. 복원 가능 RPO는 일관된 base backup, 연속 WAL/log, 암호키/버전/설정·무결성 및 실제 restore 결과에 의존. RTO에는 감지/선언/권한·새 인프라/전송/restore/replay·정합/서비스 검증·전환을 포함. 
## 사본과 의존
논리 백업은 객체/버전 전환·검토에 유용할 수 있으나 규모/일관성/권한을 확인. 물리 백업과 WAL 기반 PITR은 engine 버전·archiving·restore target/타임라인·키를 검증. [PG WAL](https://www.postgresql.org/docs/current/wal-intro.html). replica는 삭제/논리 오류를 복제할 수 있고 동일 계정/물리 위치의 snapshot은 독립 장애 도메인이 아님. 보존 정책은 비용/법/권리·immutable/offline/별도 권한/복호화 가능성을 고려. 3-2-1은 출발점이지 복구 증명 아님.
## 리허설
격리 대상에 실제 복원, checksum/row count와 업무 불변식·누락/권한·실제 읽기/쓰기, 목적 시점, 복구 소요/실패 원인. 원본/운영을 덮어쓰지 않는다. 여러 DB/외부 queue의 consistent cut 및 중복 side effect 복구. [OpenZFS snapshots](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Datasets/Snapshots%20and%20Clones.html) 및 [send/receive](https://openzfs.github.io/openzfs-docs/Basic%20Concepts/Operations/Send%20and%20Receive.html) snapshot/replication 의존 확인.
## 판정
백업 job green·파일 존재·hash 확인·복원 성공·제품 복구는 서로 다른 evidence. 실물 restore 전 RTO/RPO 달성 미검증. [공유 SQLite fixture](../../../docs/refactoring-plan-v2/staging/examples/data_contract_fixtures.py)는 작은 DB의 backup/reopen만 검사.
