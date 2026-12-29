# 백업과 재해 복구: 복원 가능한 시점의 증명

PostgreSQL 19 Continuous Archiving/PITR S07(28–38행)은 물리 base backup과 WAL 기록을 연결하여 복구하는 방식 및 필요한 WAL 연속성을 명시한다. 백업 파일이 존재하는 것과 복구 가능한 target이 존재하는 것은 별개다.

## 검증의 계층
1. 작업 성공: exit code와 backup manifest.
2. 사본 무결성: checksum/읽기 가능/복호화/필요 log와 base 관계.
3. 복구 성공: 격리 환경의 실제 restore/replay, 목표 시점·timeline.
4. 제품 복구: 사용자 업무 불변식·권한·schema·외부 의존성, 읽기/쓰기와 중복 효과 확인.
RPO는 허용 손실 범위와 실제 마지막 복원 가능 시점의 차이를 측정. base backup 최신이라도 log가 빠지거나 key가 없으면 목표 시점에 도달하지 못할 수 있다. RTO에는 감지/결정/인프라 준비/전송/복원/정합/서비스 전환이 포함된다. restore 한 단계의 시간만 보고 RTO를 충족했다고 주장하지 않는다.
backup이 replica·snapshot과 같은 계정/풀/키·권한으로 동시에 사라질 수 있는지 검토. 3-2-1은 후보 기준, retention/삭제 권리/immutable 및 오프라인 사본/키 회수와 접근 권한을 업무 영향에 맞춰 결정. 복원 리허설은 승인된 격리 대상에서 실행하고 기존 운영 DB에 덮어쓰지 않는다.

## 실물
임시 디렉터리의 SQLite online backup으로 독립 사본을 만든 뒤 원본을 변경하고 사본을 다시 열어 integrity_check 및 주문 합계를 확인. SQLite 3.46.1의 작은 파일 복원 사례이며 PG WAL/PITR, 원격 사본·장비·실제 RPO/RTO는 NOT_RUN.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
