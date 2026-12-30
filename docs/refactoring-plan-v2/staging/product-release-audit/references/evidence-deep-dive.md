# product-release-audit — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·워크플로를 유지하는 선택 참고 자료.

출시 판정은 핵심 사용자 가치와 실제 릴리스 digest·지원 표면·운영 복구를 연결한다. 가상 웹앱은 진입→작성→저장→재조회→오류 복구, 로컬 AI는 실제 기기/모델/응답/메모리·오프라인, SDK는 독립 소비자의 설치/호환/오류/upgrade, 창작 제품은 실제 렌더·플레이·미감/반응성. 단일 CI green 또는 서명 성공을 전체 제품 정상으로 확대하지 않는다.
판정 예: 필수 저장 회귀 FAIL → NO_GO. 필수 실제 기기 검증 NOT_RUN이고 확인된 차단 결함 없음 → INSUFFICIENT_EVIDENCE. 모든 필수 PASS와 잔여 위험을 명시하고 권한자가 승인한 제한 조건이 존재 → CONDITIONAL_GO 후보. 필수 PASS라도 제한 승인 누락이면 조건부 출시 확정 금지. N/A는 근거와 범위 확인이 필요. 복구 계획의 실제 데이터 호환성·운영 경보·담당/중단 조건을 점검한다.
현재 staged 후보는 자동 등록/배포하지 않는다. 합성 판정 fixture와 실제 HTML 비교 원본은 출시 감사의 일부 계약만 보여준다. 실제 RC·운영·복구·독립 reviewer/A/B/C 없이 제품 승인·배포 금지.

## 근거 범위
https://sre.google/sre-book/reliable-product-launches/ — SEARCH_EXCERPT_ONLY: 위험에 맞춘 launch checklist와 자동화의 역할. 실제 반환된 검색 발췌 범위만 참조. 전체 원문 검토 또는 실제 효과 입증 아님.
[합성 계약](../../examples/global_contracts_b.cjs), [상태 비교 HTML](../../examples/global-studies/state-study.html). 실제 브라우저·모델·독립 검증 미수행.
