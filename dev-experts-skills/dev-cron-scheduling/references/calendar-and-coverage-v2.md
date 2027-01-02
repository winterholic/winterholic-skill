# 스케줄링: 실행 시각과 데이터 확보를 구분한다
2026-12-31 · 전문 판단
systemd 공식 [timer](https://www.freedesktop.org/software/systemd/man/260/systemd.timer.html) 검색 발췌 확인. OnCalendar의 wall clock, monotonic timer, Persistent의 missed trigger 및 randomized delay 의미는 설치 버전별 확인. catch-up trigger가 누락된 모든 업무 구간을 재실행한다는 뜻은 아님.
## 시간 계약
IANA timezone과 UTC instant, 예정 slot/business date, 시작/완료/재시도 시각. DST spring gap의 존재하지 않는 local time과 fall overlap의 두 instant를 정책으로 처리(스킵/이동/한 번/두 번 등). 시간 측정 deadline은 monotonic. wall clock 변경/재시작/장기 실행 및 scheduler별 misfire/coalesce/overlap 동작.
## 업무 계약
trigger와 source refresh cadence는 다름. durable run key와 expected observation range, target commit/조회 검증 이후 checkpoint, 누락 구간 backfill·중복/revision 처리. 단순 마지막 성공 시각/exit code로 데이터 확보 완료 판정 금지. 다중 worker는 실제 저장소 invariant/lease 및 fencing 등 승인된 기술로 보호.
## 검증
가상 calendar의 gap/overlap, 중복 slot·미실행 보충·성공 신호 부재, 결과 manifest 및 실패 재시도. wave11 zoneinfo의 DST와 합성 coverage를 검사; 실제 cron/systemd/APScheduler 실행은 미실행.

## v3 판단 — 예정 실행과 관측 범위를 혼동하지 않는다
[systemd.timer](https://www.freedesktop.org/software/systemd/man/257/systemd.timer.html). Persistent=는 비활성 동안 적어도 한 번 OnCalendar trigger가 누락되었을 때 재가동 시 실행을 유도하지만 모든 누락 업무 날짜별 작업의 완료를 보장하지 않는다. coalesce도 여러 trigger를 합치는 정책이지 누락 데이터 보충 자체가 아니다. scheduler 실행 ledger와 source의 기대 관측 slot/최종 target commit ledger를 분리. 마지막 성공 시각이 최근이어도 과거 구간 gap이 있을 수 있다.
IANA zone, local business date, UTC instant, DST overlap/gap 정책을 명시. 같은 현지 시각이 두 번 존재하면 run key를 UTC instant로 할지 business slot으로 할지 업무 의도에 따라 결정. 존재하지 않는 시각은 스킵/이동 등 명시. flock은 동일 lock 경로와 해당 호스트 범위의 중복 완화이며 분산 exactly-once를 보장하지 않는다. lease 만료 후 기존 worker가 쓰는 경우 권위 저장소 fencing/조건부 갱신 필요.
Python zoneinfo에서 NY 2026-11-01 01:30의 두 instant가 한 시간 차이고 03-08 02:30은 UTC 왕복 시 다른 local 시각임을 확인. 실제 cron/systemd/APScheduler/분산 worker 실행은 NOT_RUN.
