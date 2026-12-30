# Linux 운영: 프로세스 생존과 업무 readiness의 차이
systemd.service 문서 S06(119,227–230,622행)는 Type에 따른 startup 완료 판단의 차이 및 stop timeout 이후 강제 종료를 설명한다. simple이 active라고 초기화 완료나 실제 사용자 요청 성공을 뜻하지 않는다. notify는 애플리케이션이 readiness 알림을 올바르게 구현해야 한다.

## 실제 장애 분기
요청 지연이 늘 때 host CPU, runnable/wait, cgroup throttling, memory pressure/GC/swap, I/O latency·inode, fd/connection, dependency 지연을 분리. load average를 CPU utilization과 동일시하지 않는다. page cache가 크다는 사실만으로 메모리 부족을 판단하지 않는다. timer의 실행 성공과 관측 구간 전체의 데이터 적재 성공도 별개.
종료 시 in-flight 작업의 처리/취소, commit/ack, restart 이후 checkpoint, 로그의 마지막 상태를 확인. restart storm은 원인을 숨기고 의존성을 더 압박할 수 있다. 정책은 service 성격, backoff/rate limit, timeout 및 권한에 맞춰 선택. signal 이후 프로세스 종료와 업무 완료는 다르다.
비상 완화는 승인된 범위에서 적용하고 변경 전후 증거와 재현 가능한 config reconciliation을 기록한다. 긴급 장애에서 고정 순서의 모든 명령을 실행할 필요는 없다.

## 검증
loopback HTTP 서비스의 live/ready/회복을 실제 요청으로 확인. systemd manager, cgroup pressure, signal 종료, 타이머 실행, 실제 운영 호스트는 검증하지 않음. unit 문법 검사와 실제 부팅·업무 smoke를 구분.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.

## 2차 실행 검증 (2026-12-30)
실제 로컬 HTTP 프로세스/스레드와 임시 Nginx 설정의 상태 확인·정리 경로를 실행했다. 호스트 서비스·컨테이너·systemd·프로덕션 운영은 건드리지 않았고 검증하지 않았다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
