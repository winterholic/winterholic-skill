# 깊은 리뷰의 깊이는 위험에 맞춰 선택
2026-12-31 · 기존 4개 시나리오와 read-only 경계 유지. 인용된 연구 수치는 기존 앵커이며 이번 원문/대상 모델 재검증 없음.
peer-pr은 변경 도입 결함·계약, pre-submit은 제출 전 회귀·운영 준비, WIP는 결정/의존/리스크, audit은 현재 전체 시스템과 근거. 작은 명확 변경은 소수 검토, 인증/결제/데이터·이행·동시성 등 위험은 경계를 깊게 확인. 발견 개수보다 실제 영향과 정밀도.
finding = ID/위치/revision/조건/영향/근거/재현 가능성/심각도 및 최소 조치. 겹친 동일 원인 중복 제거. review agent들의 동일 관측은 독립 실험 아님; 실제 코드/테스트/공식 계약으로 반증. 못 본 범위와 미실행을 표시. 보고서 생성/리뷰 판정은 코드 변경 권한이 아니다.
합성 리뷰 finding 상태·누락 검사만, 실제 workflow.js와 독립 성능/비용 비교 미실행.

## v3 판단 — 실제 계약과 반례
scope/revision/changed files/untouched dependencies/실행 환경을 고정한다. finding은 실제 code evidence와 가능한 실패 시나리오·사용자 영향·심각도·수정 대안·재현 상태를 포함. 여러 agent가 동일 사실을 반복하면 deduplicate하고 독립 역할은 서로 다른 실패 가설이나 근거를 확인할 때만 의미 있다. false positive와 미검증을 분리하며 미실행된 테스트/리뷰를 pass로 기록하지 않는다. peer PR의 merge recommendation, 자기 점검의 readiness, 독립 audit의 coverage는 다른 verdict. 실제 agent review/사용자 코드 실행은 별도.
