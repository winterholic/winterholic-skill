# 스케줄링: 시간대와 업무 구간을 분리한다

Python zoneinfo 공식 S07(46–64행)은 DST 종료에서 fold=0과 fold=1이 다른 UTC offset을 의미함을 예시한다. Python 3.13.5 실제 fixture에서 동일 지역 01:30의 두 instant가 3600초 차이임을 확인했다. 봄 DST 전환의 존재하지 않는 시각도 UTC 왕복 결과가 다른 local hour가 되는 것을 관찰했다. 이것이 scheduler의 misfire 정책을 증명하는 것은 아니다.

## 설계 판단
작업의 intended slot은 업무일·현지 시각·UTC instant·원천 발표 주기와 분리. 예: 매일 현지 02:30 보고서를 만들 때 그 시간이 없는 날은 건너뛰기/다음 유효 시각/업무 정책에 따른 대체를 명시한다. 두 번 존재하면 한 업무 slot인지 두 실행인지 정의. UTC를 쓰는 작업과 현지 달력 일정의 의미가 다르다.
실행 성공, 예상 관측 구간의 실제 데이터, 수신 commit, 늦은 원천 갱신, backfill을 독립 지표로 관리. 중단 후 정책은 모든 slot 실행/최신만 실행/범위 병합을 작업의 의미에 따라 선택. scheduler의 overlap/misfire/coalescing·job store는 설치 버전에서 확인. 중복 실행 자체 방지와 외부 효과의 중복 방지는 별개.
## 검증
operational_contracts.py에서 실제 IANA timezone conversion 두 건 확인. APScheduler/cron/systemd timer 및 지역 달력, job restart·multi-worker·실제 배치 수신은 NOT_RUN. 알림 기한은 고정 주기 배수보다 업무 deadline·원천 지연 및 정상 실행 시간을 반영한다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
