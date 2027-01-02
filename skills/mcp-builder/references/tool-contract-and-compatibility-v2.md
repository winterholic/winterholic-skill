# MCP 도구의 책임과 실제 계약
공식 [2026-07-28 tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) 및 [specification](https://modelcontextprotocol.io/specification/2026-07-28) 공개 발췌 확인. 실제 host/SDK가 지원하는 프로토콜 버전 및 capability 확인; 이전 버전과의 호환을 추정하지 않는다.
목적 중심 tool과 조합 가능한 작은 tool의 tradeoff, 명확한 이름·필수/선택 input·output schema 및 페이지 경계. schema 검사와 실제 서버 권한·업무 효과 검증은 별개. read/write 분리, 최소 scope, 동의 및 실패 시 미확정 결과·재조정. annotations/tool descriptions는 권한 증명 아님. 응답의 자료와 실행 지시 구분.
합성 로컬 예: 목록 조회는 페이지 cursor, 변경은 예상 version과 결과 ID; 검증된 입력이어도 권한 없으면 변화 없음. 실제 MCP transport/SDK/인증·호환 시험 별도. 원본 LICENSE 보존.

## v3 판단 — 실제 계약과 반례
[MCP versioning](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning), [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). 프로토콜 revision마다 negotiation 방식이 다를 수 있어 과거 initialize 절차와 신규 요청별 버전 정보를 혼용하지 않는다. 실제 SDK/host 지원 버전 기준 계약 테스트. list 도구는 cursor/limit/filter, mutation은 typed input·resource scope·expected revision·idempotency와 unknown 결과 조회 경로. schema valid 또는 tool annotation이 authorization을 증명하지 않는다. HTTP transport에서는 토큰 audience와 scope/주체를 검증하고 stdio 환경과 인증 모델을 혼동하지 않는다. protocol error와 업무 실패, 부분 성공을 구분. 실제 transport/SDK 연결 NOT_RUN.
