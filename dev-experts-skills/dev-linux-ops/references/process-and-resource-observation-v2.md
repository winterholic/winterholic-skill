# Linux 운영: 관측된 상태에서 원인을 좁힌다
2026-12-31 · 전문 판단
systemd [service](https://www.freedesktop.org/software/systemd/man/257/systemd.service.html) 검색 발췌 확인. Restart=on-failure는 장기 서비스의 선택 후보, start rate limit과 정상 관리자 stop 예외 확인.
## 실행 경계
실제 unit/manager, PID/exit code·signal, journal의 boot/time 범위, working directory/env/사용자/권한/파일·포트. unit 설정 변경과 daemon reload, service reload/restart 의미 분리. 컨테이너 orchestrator/서비스 매니저가 이미 있으면 중첩 supervisor의 경쟁을 피한다. restart loop는 원인 관측을 가리므로 제한·backoff 및 상태를 기록.
## 자원
load average와 CPU utilization은 다름. CPU throttling/cgroup quota, memory available·RSS·page cache·swap·OOM, disk bytes/inodes, I/O wait·latency, 파일 descriptor/connection. host와 container scope를 구분. 높은 cache 사용을 메모리 누수로 확정하지 않는다.
## 변경
현재 설정/서비스 상태 및 복구 지점을 확보하고 승인된 범위의 최소 변경. 운영 권한·데이터 보존, 원격 연결 변경은 독립 회복 경로 확인. health와 실제 기능·로그 및 버전 대조. wave11 local signal fixture는 systemd 서비스/운영 호스트 테스트가 아니다.
