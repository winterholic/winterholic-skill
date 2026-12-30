# CS: 이름·열린 객체·내구성의 차이
Python os.replace 문서 S02 §os.replace는 같은 파일시스템 등 성공 조건에서 이름 변경의 원자성을 설명한다. 파일 이름의 교체가 열린 file descriptor의 객체 정체성 또는 전원 손실 후 내구성 보장을 뜻하지 않는다.
## 실행과 관측
임시 파일에 새 설정을 작성하고 rename으로 교체하면 새 open은 새 객체를, 기존 열린 handle은 기존 객체를 볼 수 있다(POSIX 계열). 이를 설정 reload와 버전 혼재 설계에 반영한다. crash durability는 파일·부모 디렉터리 동기화와 filesystem/storage 지원 및 오류 처리 정책을 별도 검토. 기존 영속 계층을 활용하고 단일 정상 실행으로 전원 장애 안전을 단정하지 않는다.
프로세스 주소 공간, thread의 공유 heap, virtual/resident memory, page cache, allocator의 retained pages 및 cgroup 제한을 구분. RSS가 줄지 않는다고 누수라 단정하지 않는다. CPU 시간과 wall time, runnable/blocking, context switch, page fault의 관찰 단위를 나눈다. OS 명세와 설치된 kernel/filesystem의 지원 조건을 함께 확인; 구현 관측을 일반 명세로 취급하지 않는다.
## 실물
임시 디렉터리에서 파일 교체 후 기존 reader='old', 새 경로='new' 실제 관측. 커널 crash·fsync 실패·Windows portability·장치 durability 및 부하 측정 NOT_RUN.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
