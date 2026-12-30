# NAS와 스토리지: 내구성과 가용성을 구별
2026-12-31 · 전문 판단
OpenZFS 공식 [zpool-scrub](https://openzfs.github.io/openzfs-docs/man/8/zpool-scrub.8.html) 검색 발췌 확인: scrub은 저장된 데이터를 검사하며 resilver는 알려진 최신화 대상에 집중. 실제 버전/feature 차이 확인.
## 데이터
RAID/mirror는 일부 장치 장애 내성, snapshot은 특정 시점의 논리 사본, 독립 backup은 삭제/풀 손실 등 별도 복구. 파일 시스템 checksum은 오류 검출이며 수리에는 정상 중복 데이터가 필요. scrub/resilver는 I/O와 메모리를 소비하므로 degraded 상태와 workload 관측, 중단/재개 의미 확인.
## 용량과 운영
usable capacity와 raw disk capacity, parity/mirror, metadata/reserved space, snapshot retained blocks, compression의 실제 효과. 디스크 크기·CMR/SMR, latency·IOPS·순차/랜덤 workload, rebuild 시간의 실제 데이터/부하 영향. SMART 정상만으로 무결성 확정 금지. SMB/NFS 권한·파일 잠금·client cache, fsync와 안정 저장 계약 구분.
## 검증
자체 테스트 데이터의 checksum·snapshot/restore·별도 사본, 손상 검출과 복구 가능성. 실제 장치 교체·ZFS pool·NAS 성능 미실행. wave11 파일 manifest는 무결성 일부만 검증.
