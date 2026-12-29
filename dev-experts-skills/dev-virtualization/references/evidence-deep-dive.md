# 가상화: 명목 자원 합계와 실제 실패 도메인
Proxmox 공식 storage/VM 문서 S12a/S12b는 이번에 접근 실패. 아래는 기존 reference와 일반적인 설계 지식의 합성으로, PVE 특정 버전 동작이나 최신 지원 상태에 대한 검증된 사실로 취급하지 않는다.

## 선택
VM의 guest kernel, container의 host kernel 공유, 실제 장치/ABI/권한/driver 및 관리 비용을 비교. 호스트 전원/스토리지/네트워크가 같으면 guest가 별도라도 같은 물리 장애 도메인이다. 다른 host에 둔 사본도 같은 계정/키/스토리지에 의존할 수 있다.
예: guest 할당 12+12+8=32GiB, host와 여유를 제외한 28GiB라면 4GiB 초과. 실제 동시 사용/ballooning/cache/host pressure에 따라 허용 여부가 달라지며 명목 overcommit만으로 장애를 확정하지 않는다. vCPU runnable load, memory pressure, thin data/metadata, snapshot 증가, I/O latency·rebuild 비용을 추적. ARC 고정 비율·storage 80% 같은 값은 관측과 업무 위험에 맞춰 결정.
snapshot의 crash consistency와 app consistency, 독립 backup·restore·복호화·부팅·network identity·업무 데이터 검증을 구분. migration/rollback/장치 재구성은 승인된 환경에서 검증.

## 실물
guest memory 산술만 확인. 실제 hypervisor, thin provisioning, ZFS/ARC, guest restore 및 성능은 NOT_RUN. 공식 versioned docs의 원문 확보와 실제 환경에서의 복구 리허설을 후속 검증 과제로 기록.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
