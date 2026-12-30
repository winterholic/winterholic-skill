# CS 기초: 추상화 아래의 실제 자원
기존 OSTEP/CS 원전 앵커 유지(전문 미재열람).
## 자원
프로세스 주소 공간·스레드 공유·scheduler·context switch, virtual memory/page fault/working set·cache. 메모리 지표(RSS, virtual size, heap, shared pages) 의미가 다르며 단일 합으로 실제 물리 사용을 확정하지 않는다. fd, queue, thread, socket, disk/inode는 모두 제한 자원. CPU time과 wall time, waiting·I/O·lock·throttling을 분리.
## 파일
write가 반환된 것, OS page cache, fsync, 파일 시스템·장치의 실제 durable guarantee 구분. 같은 파일시스템의 rename/replace 원자적 namespace 변경과 전원 장애 후 내구성은 별개. 필요한 데이터와 디렉터리 sync·플랫폼/FS 보장 확인. buffered I/O, partial read/write, EOF.
## 검증
격리된 로컬 파일·subprocess·메모리/시간 관측을 사용. wave11 fixture는 local atomic replacement와 stream 일부를 확인했으며 wave12에서는 별도 OS 내구성 시험 없음; power loss/실제 커널/장치 병목은 별도. 추정과 측정 결과를 구분.
