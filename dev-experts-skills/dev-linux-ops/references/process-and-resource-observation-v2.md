# Linux 운영: 관측된 상태에서 원인을 좁힌다
2026-12-31 · 전문 판단
systemd [service](https://www.freedesktop.org/software/systemd/man/257/systemd.service.html) 검색 발췌 확인. Restart=on-failure는 장기 서비스의 선택 후보, start rate limit과 정상 관리자 stop 예외 확인.
## 실행 경계
실제 unit/manager, PID/exit code·signal, journal의 boot/time 범위, working directory/env/사용자/권한/파일·포트. unit 설정 변경과 daemon reload, service reload/restart 의미 분리. 컨테이너 orchestrator/서비스 매니저가 이미 있으면 중첩 supervisor의 경쟁을 피한다. restart loop는 원인 관측을 가리므로 제한·backoff 및 상태를 기록.
## 자원
load average와 CPU utilization은 다름. CPU throttling/cgroup quota, memory available·RSS·page cache·swap·OOM, disk bytes/inodes, I/O wait·latency, 파일 descriptor/connection. host와 container scope를 구분. 높은 cache 사용을 메모리 누수로 확정하지 않는다.
## 변경
현재 설정/서비스 상태 및 복구 지점을 확보하고 승인된 범위의 최소 변경. 운영 권한·데이터 보존, 원격 연결 변경은 독립 회복 경로 확인. health와 실제 기능·로그 및 버전 대조. wave11 local signal fixture는 systemd 서비스/운영 호스트 테스트가 아니다.

## v3 판단 — 재시작 전에 구분해야 할 증상
같은 서비스가 exit 0, signal, OOM kill, watchdog timeout, dependency 실패 중 무엇으로 종료되었는지 unit status·journal boot/time 범위·cgroup memory.events 등 가용 증거에서 구분. systemd restart 정책과 rate limit은 retry 폭주를 줄일 수 있으나 실제 데이터 수집/처리 실패를 감지하지는 않는다. 장애 확산이 급하면 안전한 완화를 우선하고 필요한 증거를 병행 보존한다.
df와 du가 불일치하면 inode, mount, snapshot, reserved blocks, 열린 삭제 파일을 분리. 열린 log 파일은 unlink되어 경로가 사라져도 handle이 닫힐 때까지 접근 가능하며 공간이 남을 수 있다. 실제 owner를 확인해 log rotation/reopen 정책을 사용하고 임의로 운영 fd나 프로세스를 종료하지 않는다.
서비스 유닛 변경 시 실제 사용자·WorkingDirectory·환경·sandbox 권한·절대 경로 및 독립 복구 경로 확인. 로컬 Linux에서 TERM 처리와 열린 삭제 파일 관찰 통과. 실제 systemd manager/cgroup 운영 변경은 NOT_RUN.
