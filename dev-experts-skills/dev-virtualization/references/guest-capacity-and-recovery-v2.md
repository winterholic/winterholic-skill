# 가상화: 게스트 격리와 자원 과약속
2026-12-31 · 전문 판단
기존 Proxmox VE 공식 앵커 유지. 이번 Proxmox 원문 전문 및 설치 버전 확인 미수행.
## 선택
VM은 guest kernel과 가상 하드웨어, LXC는 host kernel 공유; 호환성·격리·운영·밀도·장치 passthrough 요구로 선택. VM도 hypervisor/공유 장치의 위험이 존재. 게스트 내부 free memory와 host RSS/balloon/캐시, CPU steal/overcommit 및 I/O latency 구분.
## 용량
thin pool은 논리 할당과 실제 사용/metadata headroom 구분. 합성 host 64GiB에서 host reserve 8, 동시 guest peak 48, storage/cache 추가 10이면 여유는 -2GiB: nominal 할당이나 평균이 아닌 최대 동시 조건 확인. 중복 계산되지 않도록 실제 메모리 관측 범위를 정의. snapshots의 copy-on-write 성장, snapshot chain과 backup window, 복제/별도 실패 영역.
## 복구
게스트 파일 시스템/DB의 consistency, 설정·볼륨·암호화 키, 복원 후 네트워크 충돌 및 업무 smoke. live migration은 실제 CPU/storage/network/장치 호환 확인. thin pool saturation·노드 장애·restore를 격리 lab에서 검증. 이번 hypervisor/VM/LXC 미실행.
