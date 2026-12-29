# 게스트 자원과 복원 계약
VM은 별도 guest kernel, OS container는 host kernel 공유. 두 방식 모두 host storage/network/power 등 실패 도메인을 공유할 수 있다. VM을 독립 물리 장애 격리로 오인하지 않는다. workload의 장치/드라이버/ABI/OS·권한·운영 도구·지원 버전 기준으로 선택.
## 자원 회계
vCPU 대 실제 runnable load/host contention, RAM guest allocation·ballooning/shared cache·host pressure, storage thin provisioning·snapshot 증가·IO latency, network throughput 및 device passthrough의 제약. overcommit은 동시 peak 및 실패 영향에 따라 가능하지만 nominal 합계만으로 안정성을 보증하지 않는다. GPU passthrough와 공유 지원은 실제 하드웨어/버전/라이선스 확인.
## 복원과 전환
crash-consistent와 application-consistent snapshot의 차이, guest quiesce 및 데이터 서비스의 실제 backup contract. host/pool/계정 장애 시 독립 copy와 복호화 가능성, restore 대상의 CPU/driver/network/identity. migration은 실행 중 상태·스토리지 일관성 및 중단 시간 측정. 운영 snapshot rollback/VM 재구성은 승인 없이 수행하지 않는다.
검증: 허가된 guest의 부하, host memory/disk pressure, 독립 backup restore·실제 app data 검증 및 RTO. 장비/하이퍼바이저 없이 실제 성능이나 복구를 입증하지 않는다. Proxmox/Hypervisor 공식 버전별 문서는 후속 심층 조사 대상이다.
