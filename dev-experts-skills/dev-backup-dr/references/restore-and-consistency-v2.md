# 백업의 가치는 검증된 복구 능력이다
2026-12-31 · 전문 판단
AWS [recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html) 검색 발췌 확인: 업무 영향별 RPO/RTO, 복구 목표와 측정된 능력 구분.
## 목표와 사본
RPO=허용 데이터 손실 시간, RTO=허용 중단 시간. 장애 12:00, 검증된 복구점 11:45이면 관측 손실 창 15분. 파일 존재/크기/hash는 운송·보존 증거이지 업무 복구 증거 아님. DB 일관 snapshot/논리·물리 backup/PITR 지원 및 WAL/로그의 연속성. 파일과 DB의 정합 시점, 구성/암호화 키/권한/의존 서비스도 포함.
## 독립성
3-2-1은 유용한 출발점, 실패 영역·권한/보존·오프사이트·불변/오프라인 사본을 실제 위협과 비용에 맞춤. 복제/RAID/snapshot은 가용성과 rollback에 유용하나 원본과 동일 실패 영역을 공유할 수 있다. 삭제/보존 정책과 암호화 키 복구를 검증.
## 리허설
격리된 새로운 위치에서 복원→integrity/manifest→업무 row/관계·표본 과업→시간·최신 recoverable point→미검증 의존 기록. 원본 운영 데이터를 덮지 않는다. wave11 SQLite backup API/독립 파일 복원, 변조 manifest 검출은 로컬 증거; 실제 운영 DB/PITR·DR 전환 미실행.

## v3 판단 — 복구할 수 있는 가장 최신 일관 시점
파일 hash가 맞아도 DB와 객체 저장소의 일관 시점이 다르면 주문은 남고 첨부가 없을 수 있다. 필요한 경우 DB의 backup API/PITR와 WAL 연속성, 다른 저장소의 version/manifest를 일관된 업무 경계로 연결. encrypted backup은 복구 환경에서 키/권한이 실제 사용 가능한지 확인하며 동일 계정 침해로 모든 사본이 삭제되는 구조를 피한다.
복구 리허설은 격리된 새 위치에서 수행하며 원본 덮어쓰기 금지. restore tool 성공 → integrity/관계/업무 불변식 검사 → 실제 사용자 과업 → 필요 시 네트워크/의존 서비스 전환까지 단계별 측정. RPO는 백업 스케줄이 아니라 실제 recoverable point의 손실 창, RTO는 DB 복원 시간뿐 아니라 의존성 재가동과 업무 재개까지 포함.
공용 SQLite backup API로 별도 파일에 복원해 integrity_check 및 주문 건수/총액을 확인. 원본의 이후 commit이 복원본에 섞이지 않음을 확인했다. 실제 PostgreSQL/PITR/오프사이트/암호화 키/재해 전환은 NOT_RUN.
