# 달력·관측 범위·복구
## 시간의 의미
UTC instant, local wall time, 업무일/거래일, 원천 발표 시점과 scheduler trigger를 구분. DST의 존재하지 않는 시각과 두 번 존재하는 시각은 업무 정책으로 처리. 날짜를 고정 24시간 초로 더하는 것과 다음 local date를 계산하는 것이 다를 수 있다. 실제 scheduler/version의 misfire/coalesce/overlap·persistent job store를 확인.
## 실행 계약
job key=(task, intended slot, scope), 실행 시작/종료, source coverage, 실제 저장/receipt. 중복 실행 방지와 이미 발생한 외부 부수효과의 멱등성은 별개. missed slot의 재실행 범위와 늦게 발표된 데이터 재수집 정책을 구분. 지연 허용·deadline·backpressure·동시 작업·의존 공급원·장애 알림을 업무 중요도별 설정.
## 검증
DST 전환, 휴장일/미발표, 중단 후 재시작, duplicate, partial success, source 지연과 실제 누락, stale data. 합성 달력에서 expected slot과 observed receipt를 대조한다. 마지막 실행 성공만으로 완전성을 주장하지 않는다.
