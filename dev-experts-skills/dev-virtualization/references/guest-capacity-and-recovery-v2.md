# 가상화: 게스트 격리와 자원 과약속
2026-12-31 · 전문 판단
기존 Proxmox VE 공식 앵커 유지. 이번 Proxmox 원문 전문 및 설치 버전 확인 미수행.
## 선택
VM은 guest kernel과 가상 하드웨어, LXC는 host kernel 공유; 호환성·격리·운영·밀도·장치 passthrough 요구로 선택. VM도 hypervisor/공유 장치의 위험이 존재. 게스트 내부 free memory와 host RSS/balloon/캐시, CPU steal/overcommit 및 I/O latency 구분.
## 용량
thin pool은 논리 할당과 실제 사용/metadata headroom 구분. 합성 host 64GiB에서 host reserve 8, 동시 guest peak 48, storage/cache 추가 10이면 여유는 -2GiB: nominal 할당이나 평균이 아닌 최대 동시 조건 확인. 중복 계산되지 않도록 실제 메모리 관측 범위를 정의. snapshots의 copy-on-write 성장, snapshot chain과 backup window, 복제/별도 실패 영역.
## 복구
게스트 파일 시스템/DB의 consistency, 설정·볼륨·암호화 키, 복원 후 네트워크 충돌 및 업무 smoke. live migration은 실제 CPU/storage/network/장치 호환 확인. thin pool saturation·노드 장애·restore를 격리 lab에서 검증. 이번 hypervisor/VM/LXC 미실행.

## v3 판단 — 논리 할당과 실제 실패 영역
VM의 guest 내부 메모리와 host RSS, ballooning, cache/ARC를 중복 합산하지 않는다. thin provisioned disk의 논리 합과 pool 실제 data/metadata, snapshot copy-on-write 증가량은 서로 다른 용량이다. guest에서 파일 삭제 후 discard/TRIM이나 backing storage 정책에 따라 pool 공간 회수가 지연될 수 있다. 경보는 pool별 free bytes/metadata와 실제 증가 추세로 설정.
snapshot은 storage가 살아 있는 경우 시점 복구에 유용하나 application-consistent backup이나 독립 실패 영역과 동일하지 않다. guest DB quiesce/backup API, VM config·network·키까지 복원해 isolated network에서 부팅/업무 기능을 확인한 뒤 연결한다. 같은 호스트의 DNS/VPN/스토리지에만 관리 경로를 의존하지 않는다. HA는 quorum, fencing, 공유 스토리지, 장애 시 잔여 capacity의 실제 계약이다.
기존 Proxmox 앵커 유지; 실제 hypervisor/VM/LXC/스토리지 용량 시험 미수행. 로컬 독립 SQLite 파일 복원은 guest restore의 대체가 아니다.
