# 스케줄링: 실행 시각과 데이터 확보를 구분한다
2026-12-31 · 전문 판단
systemd 공식 [timer](https://www.freedesktop.org/software/systemd/man/260/systemd.timer.html) 검색 발췌 확인. OnCalendar의 wall clock, monotonic timer, Persistent의 missed trigger 및 randomized delay 의미는 설치 버전별 확인. catch-up trigger가 누락된 모든 업무 구간을 재실행한다는 뜻은 아님.
## 시간 계약
IANA timezone과 UTC instant, 예정 slot/business date, 시작/완료/재시도 시각. DST spring gap의 존재하지 않는 local time과 fall overlap의 두 instant를 정책으로 처리(스킵/이동/한 번/두 번 등). 시간 측정 deadline은 monotonic. wall clock 변경/재시작/장기 실행 및 scheduler별 misfire/coalesce/overlap 동작.
## 업무 계약
trigger와 source refresh cadence는 다름. durable run key와 expected observation range, target commit/조회 검증 이후 checkpoint, 누락 구간 backfill·중복/revision 처리. 단순 마지막 성공 시각/exit code로 데이터 확보 완료 판정 금지. 다중 worker는 실제 저장소 invariant/lease 및 fencing 등 승인된 기술로 보호.
## 검증
가상 calendar의 gap/overlap, 중복 slot·미실행 보충·성공 신호 부재, 결과 manifest 및 실패 재시도. wave11 zoneinfo의 DST와 합성 coverage를 검사; 실제 cron/systemd/APScheduler 실행은 미실행.
