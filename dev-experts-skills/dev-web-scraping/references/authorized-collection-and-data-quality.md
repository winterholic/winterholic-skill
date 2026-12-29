# 허용된 수집과 데이터 품질
공식 API/공개 데이터셋/공급 계약을 먼저 검토. [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)의 robots 규칙은 접근 허가 그 자체가 아니다. 대상 소유자의 허용 범위·약관·권리·개인정보 및 실제 요청 예산을 확인. 허용이 불확실하거나 서비스가 접근을 거부하면 중단하고 공식 경로/허가를 찾는다. 로그인 제한·차단·CAPTCHA·유료벽·접근 제어를 우회하지 않는다.
## 품질
허용된 데이터의 schema/observation time/availability/revision, expected vs received coverage, source locator, license/retention 및 destination receipt. 정상 응답·빈 결과·형식 변경·일시 오류·접근 거부를 구분. 일부 데이터가 바뀌어도 이전 값을 무조건 덮지 않는다. 수집 성공을 목적지 저장 성공으로 보고하지 않는다.
## 검증
자체 로컬 HTML/CSV와 mock API의 정상/누락/형식 변경·중복/정정·오류 중단. 외부 요청/차단 회피/자동화된 타사 탐색 없이 파서·정합 계약만 검사. 실제 공급원과 허용 접근 범위의 확인 전 운영 수집 가능성 주장 금지.
