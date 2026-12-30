# 백업의 가치는 검증된 복구 능력이다
2026-12-31 · 전문 판단
AWS [recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html) 검색 발췌 확인: 업무 영향별 RPO/RTO, 복구 목표와 측정된 능력 구분.
## 목표와 사본
RPO=허용 데이터 손실 시간, RTO=허용 중단 시간. 장애 12:00, 검증된 복구점 11:45이면 관측 손실 창 15분. 파일 존재/크기/hash는 운송·보존 증거이지 업무 복구 증거 아님. DB 일관 snapshot/논리·물리 backup/PITR 지원 및 WAL/로그의 연속성. 파일과 DB의 정합 시점, 구성/암호화 키/권한/의존 서비스도 포함.
## 독립성
3-2-1은 유용한 출발점, 실패 영역·권한/보존·오프사이트·불변/오프라인 사본을 실제 위협과 비용에 맞춤. 복제/RAID/snapshot은 가용성과 rollback에 유용하나 원본과 동일 실패 영역을 공유할 수 있다. 삭제/보존 정책과 암호화 키 복구를 검증.
## 리허설
격리된 새로운 위치에서 복원→integrity/manifest→업무 row/관계·표본 과업→시간·최신 recoverable point→미검증 의존 기록. 원본 운영 데이터를 덮지 않는다. wave11 SQLite backup API/독립 파일 복원, 변조 manifest 검출은 로컬 증거; 실제 운영 DB/PITR·DR 전환 미실행.
