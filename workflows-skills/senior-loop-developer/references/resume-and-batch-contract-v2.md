# 리뷰 처리: 상태를 보존하고 한 번에 의미 있는 단위를 닫는다
2026-12-31 · 기존 1라운드 하드캡/위임·검증 배치 구조 유지. 스크립트/모델 설정 미변경.
입력 finding ID와 원본 revision, 최신 head/사용자 변경/중복, 판정과 근거, 처리 담당·의존 관계, 영향 범위·검증 방법. 처리 상태 pending/false-positive/deferred/fixed-unverified/verified. 유효 판정과 실제 수정 성공은 별개. 회귀 실패는 verified가 아니다.
연관된 변경은 동일 불변식·파일/모듈·검증 단위로 묶고 겹치는 쓰기 범위를 조정한다. 독립 패스의 재현/실제 결과와 정적 판단을 구별. 넓은 위험/권한 외 작업은 명시적 보류. 사용자가 이미 허용한 범위의 작은 조치를 매번 재승인받지 않는다. 중단 시 최신 head, 처리 목록, 실제 검사 및 남은 작업을 인계, 재개 시 head와 결과 재조회. 기존 보고서/사용자 수정 보존.
합성 상태 전이 검사만; 실제 workflow.js/다중 에이전트/PR/비용 비교 미실행.

## v3 판단 — 실제 계약과 반례
큰 배치를 선호할 때 독립 findings를 묶고 겹치는 파일/업무 상태는 담당을 분리. 배치마다 target revision, scope, expected invariant, changed paths, 최소 검증, commit/remote observation, remaining items를 기록한다. 다른 작업자가 main을 갱신하면 stale base를 덮지 말고 변경을 조정한다. 사용자/프로젝트가 main 직접 반영을 허용했다면 비필수 브랜치/승인 절차를 강제하지 않되 보호 규칙·비가역 변경 승인 범위는 지킨다. retry budget/권한 부족으로 멈춘 경우 실제 미완료 상태와 resume 조건 명시. agent의 '완료'만 신뢰하지 않고 변경·증거 확인; 중복 전체 테스트 대신 변경 위험에 맞춰 실행. 실제 workflow orchestrator 미실행.
