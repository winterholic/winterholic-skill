# 스토리지와 NAS: 성능·장애 도메인·복원 가능성

OpenZFS Snapshots, Clones and Bookmarks S08(6–10행)는 copy-on-write block 참조와 live 데이터 변경에 따른 snapshot 공간 사용을 설명한다. snapshot의 filesystem 시점 일관성과 여러 앱/DB/queue의 업무 일관성은 같지 않다.

## 선택의 실제 비용
예: 영상 파일 500GB의 순차 읽기와 수많은 작은 DB write의 fsync latency는 같은 throughput 벤치마크로 평가하지 않는다. network·client cache·server queue·disk·filesystem·sync semantics를 나누고 실제 대표 크기·동시성·read/write mix·tail latency·장치 상태를 측정. CMR/SMR은 실제 모델 사양과 sustained write/rebuild 요구로 판단하며 NAS 라벨만 신뢰하지 않는다.
- redundancy는 disk failure 대응, snapshot은 과거 block 참조, replication은 다른 위치로 복제, 독립 backup은 별도 실패 도메인의 복원 수단. 서로 대체하지 않는다.
- 논리 용량과 parity/metadata/reserved/snapshot/압축/데이터 변화·rebuild headroom의 실제 usable capacity를 구별. 가득 찬 pool의 확장·삭제·복구 비용을 고려.
- SMART 속성 하나로 disk/케이블 장애를 확정하지 않는다. 추세·I/O 오류·scrub/장치 상태와 vendor 의미를 비교한다. 파괴적 pool 작업·disk 교체는 승인된 장비 식별/상태/백업 확인 없이는 진행하지 않는다.
- SMB/NFS/로컬 FS의 permission, locking·durability·클라이언트 cache와 실제 OS 지원을 확인. DB/VM workload에는 vendor 지원 및 flush/failure 조건을 검증.

## 검증
현재 ZFS/NAS/디스크 미보유 환경: pool operation·snapshot restore·장치 benchmark NOT_RUN. SQLite 파일 사본 테스트를 NAS/ZFS의 복구 증거로 사용하지 않는다.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
