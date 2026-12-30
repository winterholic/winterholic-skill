# 출시 감사의 증거 표면
Google SRE Reliable Product Launches https://sre.google/sre-book/reliable-product-launches/ (2026-12-31 검색 발췌 확인): 출시의 위험과 맥락에 맞춘 준비 및 checklist 적용. W3C WCAG-EM https://www.w3.org/TR/WCAG-EM/ (동일 날짜 검색 발췌 확인): 범위·탐색·대표 표본·평가·보고. WCAG 적합성의 평가 방법과 전체 제품의 출시 승인 기준은 다르다.
## 범위 고정
제품 의도·핵심 사용자/과업·요구 ID, 버전/commit/build/deployment, 환경/기기/역할/데이터, 접근 권한, 출시 대상·변경 위험·필수 게이트. 이전 검증의 환경/버전·freshness·변경 영향을 확인한 경우 재사용하고 그렇지 않으면 재검증. 단일 스크린샷/CI 성공만으로 실제 제품 결과를 확정하지 않는다.
| 제품 | 필수 후보 증거 | 착시 |
|---|---|---|
| 웹 | 실제 RC 핵심 journey, 입력/키보드/모바일, 실패/복구 | 데스크톱 렌더만 통과 |
| 모바일 | 실제 장치·권한·복원·서명/배포 대상 | simulator만 |
| 로컬 AI | 모델/런타임·오프라인·품질·메모리/열·장치 | 모델 응답=정답 |
| SDK | 외부 설치·지원 버전·migration·public contract | 내부 test 숫자 |
| 게임/3D | 플레이·조작/복구·장면·frame time·접근성 | FPS/기능 수 |
| 창작/교육 | 실제 렌더·음향/권리 또는 실습/채점·학습 목표 | 생성 성공/문항 수 |
필수 게이트는 출시 범위와 실패 영향에서 정의하며 모든 제품에 모든 항목을 강제하지 않는다. 사용자 데이터 정합, 지원·모니터링·복구/rollback·용량/운영 담당 등 변경 위험에 맞추고 보안/개인정보/권리 증거를 포함한다.
## 증거 레코드
finding_id, requirement_id, version, environment, scenario, expected, observed, artifact_ref, reproduction, severity, user_impact, evidence_status, owner, next_action. PASS/FAIL/NOT_RUN/NOT_APPLICABLE(근거 필요). 실제 사용 표면과 합성/정적 테스트 구별. 독립 재현·증거 강도·영향 범위와 불확실성을 기록. 민감 정보 redaction; 접근 없으면 미검증으로 둔다.
