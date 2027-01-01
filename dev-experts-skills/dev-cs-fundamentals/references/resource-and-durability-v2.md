# CS 기초: 추상화 아래의 실제 자원
기존 OSTEP/CS 원전 앵커 유지(전문 미재열람).
## 자원
프로세스 주소 공간·스레드 공유·scheduler·context switch, virtual memory/page fault/working set·cache. 메모리 지표(RSS, virtual size, heap, shared pages) 의미가 다르며 단일 합으로 실제 물리 사용을 확정하지 않는다. fd, queue, thread, socket, disk/inode는 모두 제한 자원. CPU time과 wall time, waiting·I/O·lock·throttling을 분리.
## 파일
write가 반환된 것, OS page cache, fsync, 파일 시스템·장치의 실제 durable guarantee 구분. 같은 파일시스템의 rename/replace 원자적 namespace 변경과 전원 장애 후 내구성은 별개. 필요한 데이터와 디렉터리 sync·플랫폼/FS 보장 확인. buffered I/O, partial read/write, EOF.
## 검증
격리된 로컬 파일·subprocess·메모리/시간 관측을 사용. wave11 fixture는 local atomic replacement와 stream 일부를 확인했으며 wave12에서는 별도 OS 내구성 시험 없음; power loss/실제 커널/장치 병목은 별도. 추정과 측정 결과를 구분.

## v3 판단 보강 — 보이는 완료와 durable 완료
[Linux fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html). 파일 내용의 sync와 디렉터리 항목의 sync는 별개이며 rename의 관찰 원자성만으로 전원 장애 후 존속을 주장할 수 없다. 로컬 파일 설정 교체는 같은 디렉터리 임시 파일 작성·flush/fsync·원자적 replace·디렉터리 fsync의 각 실패를 확인한다. fsync 자체가 오류를 반환할 수 있으므로 성공 기록을 선행하지 않는다. 동시 writer·권한·메타데이터·파일시스템/스토리지 보장과 복구 정책은 별도 설계한다. 실패가 rename 이후 발생했다면 변경이 보일 수 있어 단순 rollback 성공을 가정하지 않는다.
실행 근거: Python 격리 임시 디렉터리에서 파일 및 디렉터리 fsync, replace 후 기존 열린 핸들이 old, 새 경로가 new를 읽는 것을 확인. power-loss, NFS, Windows, 장치 내구성은 확인하지 않았다.
