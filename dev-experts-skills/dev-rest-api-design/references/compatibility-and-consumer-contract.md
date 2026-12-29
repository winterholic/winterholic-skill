# API 호환과 소비자 계약
API 안정성은 source/wire/semantic의 서로 다른 축. 필드 추가라도 strict deserializer, enum exhaustive, default 변경, 새로운 오류, 정렬/페이지 크기/단위 변경은 기존 소비자에 영향을 줄 수 있다. OpenAPI diff만으로 행동 호환을 보장하지 않는다. [Google AIP-180](https://google.aip.dev/180) 일부 확인; Google API의 호환성 가이드를 일반 HTTP API에 맥락 맞게 전이. 공개 안정 API와 통제된 내부 API의 migration 의무가 다를 수 있다.
HTTP method의 안전/멱등 의미와 업무 멱등성을 구별. POST의 idempotency key는 대상 범위·payload 일치·만료/중복 결과·동시 요청·부분 성공 규약. cursor는 stable sort/tie-breaker와 데이터 갱신 중 중복/누락 계약을 명시. 오류는 machine-readable code/필드, retry 가능성, 실제 status, request ID, 민감정보 미노출.
기존 consumer fixture로 정상/추가 필드/unknown enum/기본값 변경/페이지 변화/오류 응답 테스트. 버전 정책/지원 기간·deprecation과 migration·운영 관측·롤백. 신규 SDK는 실제 package와 외부 consumer 검증 별도. 문서/경로가 예측 가능해도 사용자 업무 계약이 깨지면 실패.
