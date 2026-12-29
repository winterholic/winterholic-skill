# 서비스 준비와 자원 진단
[systemd.service](https://www.freedesktop.org/software/systemd/man/257/systemd.service.html)의 Type=simple/exec/notify는 startup 성공 시점이 다르다. notify는 애플리케이션의 실제 readiness 알림이 필요. active 상태는 사용자 요청/데이터 처리 성공과 다르다. oneshot/timer/container supervisor 등 배포 환경의 적합한 관리 방식 선택.
## 병목 분기
CPU usage/load/실행 대기, memory resident/page cache/swap/압박, filesystem capacity/inode와 I/O latency, process/file descriptor·network, cgroup limit 및 host metric. 높은 load가 CPU 부족만을 뜻하지 않는다. 시간·service version·배포 변화와 상관. 로그 부재는 정상의 증거 아님. 일관된 증거를 확보하되 고정 진단 순서 때문에 긴급 완화를 늦추지 않는다.
## 운영 계약
작업 디렉토리/환경·의존 readiness·권한·로그 보존·restart/backoff·timeout/stop 시 데이터 정합. restart로 원인이 해결된다고 가정하지 않고 실제 사용자 과업과 scheduler coverage 확인. 긴급 조치 후 코드화 및 복구 근거 보존. 운영 서버 재시작·설정 변경은 승인 범위 안에서만.
## 검증
격리 서비스의 시작/실패/종료, readiness와 실제 동작, 장시간 작업 중 종료·재시도·로그/데이터 보존. 실제 systemd가 없으면 unit 파일 정적 검토만. 운영 telemetry 접근 없이 장애 원인 확정 금지.
