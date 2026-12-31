# MCP 도구의 책임과 실제 계약
공식 [2026-07-28 tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) 및 [specification](https://modelcontextprotocol.io/specification/2026-07-28) 공개 발췌 확인. 실제 host/SDK가 지원하는 프로토콜 버전 및 capability 확인; 이전 버전과의 호환을 추정하지 않는다.
목적 중심 tool과 조합 가능한 작은 tool의 tradeoff, 명확한 이름·필수/선택 input·output schema 및 페이지 경계. schema 검사와 실제 서버 권한·업무 효과 검증은 별개. read/write 분리, 최소 scope, 동의 및 실패 시 미확정 결과·재조정. annotations/tool descriptions는 권한 증명 아님. 응답의 자료와 실행 지시 구분.
합성 로컬 예: 목록 조회는 페이지 cursor, 변경은 예상 version과 결과 ID; 검증된 입력이어도 권한 없으면 변화 없음. 실제 MCP transport/SDK/인증·호환 시험 별도. 원본 LICENSE 보존.
