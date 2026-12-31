# W1-A — UX와 디자인시스템 통합 2026-12-31
HEAD 18da6ba833febd8ddbf1b9214546c10cf00005cb. UX EX-050 / DS EX-021. AUDIT_IN_PROGRESS. 전수 수락 아님.

확인: UX 기존 본문·evidence·interaction reference·heuristics script 전문, heuristics playbook 일부(제목/판단 규칙). DS 기존 본문·token-naming·evidence·composition reference 전문, ds-playbook/token_lint 일부(구조/판단 규칙). 기존 script/shared 원문 전수 및 실제 설치 미확인. UI의 기존 scripts/examples 감사는 별도 남음.
F-UX-01: 5명 연구 일반화, 최소 단계와 발견성의 단순 규칙, 실제 정책을 확인하지 않는 탈퇴/복구 예시. 본문·evidence·checklist runner를 정리. F-DS-01: 기존 DTCG 예제 문자열 color/dimension, typography letterSpacing 누락 및 gradient 방향 오기. 2025.10 공식 명세 기준 수정. F-DS-02: 접근성 자동 보장/variant 흡수·3층 절대화와 신규 조립 문법 충돌. 기존 본문 및 관련 references 수정. 원전 접근 범위·실제 활용·한계는 각 새 reference 하단 기록. 실제 외부 사용자나 원전 화면의 픽셀/직접 플레이 확인 아님.

실제 E-W1-A-002/003: 연결 도구의 V8 JS isolate에서 아래 두 fixture의 함수 및 assertion 함수를 직접 호출하여 결과 확인. 동일 함수의 toString()을 repo .mjs에 저장. Node 명령 실행은 미수행, browser/DB/server/DTCG 전체 parser/모델 A/B/C 미검증.
- UX: 9 assertions PASS: accept, duplicate, timeout, uncertain retry, draft preserved, retry, stale reply, success, late timeout
- DS: 4 theme/brand combinations PASS, precedence PASS, missing reference PASS, cycle PASS
새 지식은 기존 트리거·공용 하네스·설치 변경 없음. 원장 두 행 AUDIT_IN_PROGRESS. 후속: 기존 나머지 파일 원문 및 scripts 실제 환경 검증, 원전 및 사례 연구 확대, 실제 브라우저 조립/상태·시각 검증, 독립 평가. 기존 DTCG SKILL의 예제는 설명용 JSONC이며 주석 제거 후 유효한 JSON 필요; 전체 schema 검증 미실행.
