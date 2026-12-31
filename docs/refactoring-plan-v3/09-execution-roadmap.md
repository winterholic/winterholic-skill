# 09 — 실행 계획과 상태 관리

## 1. 운영 원칙
이 계획의 완료는 파일 작성 완료가 아니라 지식/판단 품질의 실제 개선. 이전 19개 웨이브는 완료율의 분자로 재사용하지 않는다. 각 스킬의 상태를 실제 evidence로 전진시킨다. 사용자가 매번 이어서 지시할 필요 없도록 한 세션에서 가능한 범위의 연관 작업을 묶어서 진행하고, 중간 결론을 Git에 보존. 승인된 작업 범위 내에서만 변경/통합; 충돌, 비가역 결정, 외부 권리/비용/권한은 별도 판단. 백그라운드 수행/지원되지 않는 도구 사용을 약속하지 않는다.

## 2. 작업 순서 (서로 독립된 트랙 병행 가능)
| 단계 | 작업 묶음 | 종료 증거 |
|---|---|---|
| W0 | 현재 HEAD/트리/설치 경로 확인, 기존 전수 감사 큐 정합, F-001/002 및 고위험 잔존 오류, 후보 격리/권리 위험 확인 | 변경 전 스냅샷, 실제 재현/판정, 위험 목록, 막힌 범위 |
| W1 | BIZ 핵심 6종(UI/UX/design-system/product/service/PRD)과 인접 creative director 수직 파일럿 | 완결된 지식 구조·실제 화면/기획·근접 대조, 독립 평가 및 사용자 피드백 가능 상태 |
| W2 | 창작 기존 6 + game/video/sound/instructional 후보, 실물 중심 심층 라이브러리 | 실제 render/clip/play/audio/학습 과제, 원전 및 비평 |
| W3 | DEV 핵심 Python/Java/TS/JS/Spring/JPA/FastAPI/React/Next/SQL/Postgres/architecture, 신규 SDK·native/on-device·graphics/game | 실제 runtime/DB/device/consumer 과제 및 회귀 |
| W4 | STOCK 공통 계약 및 22종, LIFE 고위험 먼저; 원전/실데이터/공식 절차·기존 수치 감사 | F-001 포함 정확성, 안전, PIT/비용/공식 시점 근거 |
| W5 | 나머지 BIZ 제품·연구·마케팅·경영, DEV 전 영역, LIFE 나머지 | 모든 경로 개별 감사·연구·통합·실제 타입별 증거 |
| W6 | 글로벌/워크플로우/sub/외부 23 및 신규 release audit·남은 후보, router/설치 회귀 | 기존 효율 보존, 실제 workflow/route, 권리/호환 및 후보 상태 |
| W7 | 전체 정합·독립 교차 감사, 실제 사용/holdout·퇴보·유지보수/권리, 수락 및 보고 | 스킬별 G0~G7 증거, 미수락 사유, 최종 상태 |
우선순위는 제안: 사용자가 여러 제품에서 체감하는 디자인/기획/창작과 개발 핵심·투자/생활 고위험을 먼저. 모든 그룹의 차단 오류는 웨이브 순서에 상관없이 먼저 확인한다. W1을 완료하지 않고 모든 스킬에 같은 템플릿을 뿌리는 것을 금지. W1 지식 구조와 평가 설계에서 배운 점을 W2~에 적용하되 분야별 다른 구조 허용. W3~W6에서 안전하고 독립된 연구는 병렬화할 수 있으나 모델/도구가 없으면 실제 수행한 것으로 표시하지 않는다.

## 3. 스킬별 작업 패킷 실행
(1) 큐 ID/path/domain 및 v2 개별 절 확인. (2) SKILL과 실제 기존 번들/공용 계약/호출 경로 전수 목록과 원문 감사. (3) 기존 모델 답변과 스킬 답변에서 실제로 개선할 난점 선정. (4) 전문 질문 분해, 원전·실물 조사·claim/case ledger. (5) 필요 깊이를 갖춘 지식 아키텍처, 반례와 실제 산출물 통합. (6) static 및 목표 환경 실행, 오류 교정과 기존 회귀. (7) 독립 평가/holdout·검토·실제 설치/호출 검사. (8) 증거 ID·상태·다음 작업·commit 저장. 자작·외부·라우터·하네스 제외를 구분하고 불필요한 파일을 만들지 않는다.
기존 v2 workpack의 heading/경로가 누락된 경우 개별 계획 및 Git 실제 파일에서 복구해 큐에 기록. 미확인 지식을 자동 생성해 채우지 않는다. 동일 용어가 여러 분야에서 다른 의미이면 공용 정본과 분야별 차이를 명시한다.

## 4. 상태 모델 (현재 v3 원장 초기값은 진단 전)
기존 직접 대상 BASELINE_PATCHED_PENDING_AUDIT, 기존 원본 PRESERVED_PENDING_REVIEW, 신규 CANDIDATE_IMPLEMENTED_PENDING_AUDIT, 하네스 EXCLUDED. 이는 v2 활동 이력 표시일 뿐 v3 통과 상태가 아니다.
상태 전이: AUDIT_IN_PROGRESS → AUDITED → RESEARCHED → INTEGRATED → STATIC_VERIFIED → REAL_VERIFIED → EFFECT_EVALUATED → INDEPENDENT_REVIEWED → ACCEPTED. 유지 후보 RETAINED_CANDIDATE → RETAINED_ACCEPTED(기존 품질 충분+근거). 외부 권리/접근/장치 등 BLOCKED_RIGHTS/ACCESS/RUNTIME/EVALUATION 등. REJECTED 또는 REWORK_REQUIRED는 근거와 다음 행동. 각 게이트 G0~G7는 별도 증거 ID; 상태 하나로 여러 검증을 추정하지 않는다. 원장에는 path·baseline·owner/lease(선택)·priority·wave·state·evidence·next action·blocker·revision 기록.
동일 스킬을 여러 웨이브에서 수정해도 수락 수는 한 번. 직접 대상 231, 보존 23, 신규 12는 다른 분모로 보고. 제외 1은 계산 제외. 전체 감사율/연구율/구현율/실물 검증율/수락율을 분리. v3 initial accepted=0 (수락 증거 집계 미실행), 실제 기존 품질이 0이라는 뜻 아님. 분량·commit 수·합성 테스트 건수를 목표로 삼지 않는다.

## 5. 작업과 통합
각 작업 묶음은 연관 스킬들의 원문·공용 계약과 실제 변경·검증·증거를 함께 보존. 병렬 작업 시 경로 책임과 baseline SHA, 공용 문서 변경 합의, 중복/충돌 회피. 독립 검토는 작성 맥락 없이 수행. 최신 main 확인, diff·링크·원장 상태·공용 문서 충돌 검증. 사용자 요청 범위의 commit/push 정책 준수, 강제 push/이력 삭제 금지. 진행 중 발견된 실제 결함은 계획 문서만 늘리지 말고 해당 스킬/예시/검증까지 수정. 막히면 다른 독립 패킷 진행, 해당 blocker 남기고 미수락 유지.
장기 유지보수: 지식 정본에 버전/volatility/재검증 trigger, 모델/런타임 업데이트 후 과잉 규칙/비용/성능 재평가. 사용자 실제 반려 사례를 비식별·허용 범위에서 지식과 near-miss/회귀에 환류. 전체 문서를 다시 생성하는 대신 영향을 받은 claim/case만 갱신. 현재 계획과 완료 이력을 구분하여 다음 세션이 오래된 상태를 실행하지 않게 한다.

## 6. 실행 배치 및 추가 완료 규약
W0~W6의 각 경로를 [12 실행 배치](12-executable-batches.md)에 정확히 하나씩 배정한다. 현재 작업 큐의 batch_id를 실행 단위로 사용한다. W5의 152개는 실제 도메인 배치로 분리한다. 보존 23개 개별 검토는 [13](13-preserved-path-review.md), 실제 과제와 판정 앵커는 [14](14-vertical-pilot-and-judgment-anchors.md), 연구 종료/평가 운영은 [15](15-research-closure-and-evaluation-operations.md)를 반드시 함께 적용. 각 스킬의 v2 상세 workpack은 여전히 역사적 연구 입력으로 유효하다. 현재 수행 지시와 상태는 v3만 사용한다.
