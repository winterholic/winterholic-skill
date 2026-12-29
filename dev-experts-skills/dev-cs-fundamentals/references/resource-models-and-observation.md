# OS 추상화와 실제 자원 계약
프로세스/스레드/실행기와 address space, virtual memory vs resident/working set, page cache·allocator retained memory, file descriptor와 OS handle. 메모리 해제는 즉시 RSS 감소와 같지 않다. 파일 write 성공·사용자 버퍼 flush·커널 cache·장치 내구성의 차이, 실제 filesystem과 장치의 지원을 확인. rename의 namespace atomicity와 crash durability를 구분.
## 진단
CPU 시간, runnable queue, blocking I/O·page fault·context switch, cgroup과 host. 수치 하나로 원인을 확정하지 않고 workload와 정상 baseline 비교. 순차/랜덤 접근, cache locality, 작은 할당·복사·serialization 비용. SIGTERM 처리와 crash/kill/power loss는 다른 복구 조건.
## 검증
격리된 로컬 프로그램의 자원 획득/정리, 파일 재개방, 정상 종료·오류, 제한된 메모리 조건. 실제 전원 장애/저장장치 내구성/OS scheduler는 별도 검사. 운영 서버의 상태 변경 없이 관측을 우선하고 실제 환경의 권한을 지킨다.
