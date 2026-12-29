# 완화와 복구의 증거
장애를 발견하면 영향·시점·범위·현재 상태·알려진 변경·안전한 완화 후보를 분리한다. 완화 우선이 무조건 rollback을 의미하지 않는다. migration, 외부 부수효과, 보안/안전·데이터 손상은 추가 위험이 없는 경로가 필요. 승인·권한·실제 실행 환경을 확인. 필요한 근거를 보존하면서 완화/진단을 병행할 수 있다.
rollback/feature disable/traffic shift/queue pause의 각 예상 효과·복구 비용·관찰 신호. 관측 불가/부분 장애·재시도 폭풍·stale data를 구분. 가상의 수집기: 서비스 health 회복, 예상 구간의 누락/중복, backfill·수신 원장 정합은 각각 검증. 사용자 상태와 실제 데이터 복구 전 정상 선언 금지. 재발 방지 action은 원인과 연결하고 owner/기한/회귀 fixture. 비난 없는 분석은 책임/권한/절차의 검토를 생략하는 뜻이 아니다.
[SRE Reliable Product Launches](https://sre.google/sre-book/reliable-product-launches/)의 운영 준비 관점 일부 확인. 실제 장애 기록/원문 회고는 후속 조사. 타임라인·증상/가설·확인 사실·실행/결과·미실행 및 다음 조치를 별도 보고.
