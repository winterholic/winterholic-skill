# 공급원 연동의 deadline·정합·복구
요청 단위 timeout과 전체 작업 deadline을 구분하고 DNS/connect/TLS/read/queue 등 실제 client 지원을 확인. 계층마다 독립 retry하면 시도 수가 곱으로 늘 수 있다. 제한된 retry budget·backoff/jitter·Retry-After·취소, 멱등/부수효과 확인. 실패 후 성공 여부 불명은 무조건 재실행하지 말고 원격 상태 조회/정합 검증. circuit breaker/queue/캐시는 목적에 따라 선택하고 stale 표시.
수집은 실행 주기와 공급원 갱신 주기·거래일/발표 시점·수집 가능한 역사 범위가 다르다. expected window, observed window, source timestamp/as_of, watermark, gap candidate, backfill, reconciliation을 분리. 200 응답/작업 성공으로 데이터 보존을 입증하지 않는다. 부분 수신/페이지 경계/중복/수정값/오래된 응답, 전송과 수신 저장의 receipt를 검증. 원본·정규화·소유권은 요구에 맞게 설계; 불필요한 복제 저장 강제 금지.
합성 공급원으로 timeout/429/부분·수정 데이터/중복·시간대/중단 후 누락 재수집. 허가된 sandbox만 사용. 실제 공급원 SLA/약관/호출 제한 최신 공식 확인. 이번에는 기존 evidence 문서의 사례 및 규격을 전수 재검증하지 않았다.
