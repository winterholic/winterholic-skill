# 11 — 증거 기록 양식 (선택적으로 JSON/TSV/Markdown)
경로별 기존 지식 규모에 맞게 기록한다. 양식 자체가 산출물의 품질이 아니다. 공용 증거는 한 정본, 관련 스킬은 ID 링크. 민감/비공개/권리 제한 자료는 공개 repo에 넣지 않는다.

## A. audit ledger
skill_id | baseline_sha | installed_revision_or_NOT_INSPECTED | path | section/line | claim_or_asset | KEEP/UPDATE/EXPAND/MERGE/REMOVE/UNKNOWN | finding | severity | evidence_id | action | consumer_path | verified_result
최소: 파일 열거와 읽은 범위, 기존/신규 참조 간 충돌, 오래된 버전/수치/예시, 스크립트/의존성, 호출/설치, 보존해야 할 사용자 경험. 확인한 사실과 가설 분리.

## B. research/source/claim
research question | why it changes a decision | current model/baseline gap | investigation axes | source_ids | answer and conditions | unresolved
source_id | title/author | URL/edition/section | publication_or_update | last_verified | source_type | FULL/SECTION/ABSTRACT/SNIPPET/BLOCKED | rights | volatility | scope/limitations
claim_id | assertion | conditions | source_ids | observation/interpretation/hypothesis | counterevidence | confidence/unknown | canonical_path | recheck_trigger
원전 위치와 접근 범위 필수. 출처를 확인하지 못하면 빈칸을 사실처럼 채우지 않는다.

## C. real reference / near-miss card
case_id, real/derived/synthetic/reproduction, domain/goal/audience/context, source/rights/access, directly inspected surface (screen/frame/timecode/code/log/audio/play/other), observed details, author intent vs inference, tradeoff and failure, near-miss or alternative, transfer rules, what not to copy, evaluation anchors, linked claim IDs. 실물 확인이 어려우면 BLOCKED 또는 명시적 합성으로 구분.

## D. verification record
evidence_id | skill_id(s) | revision | type(static/source/runtime/render/device/user/model/rights/install/routing) | exact command or method | env/version/input/seed | output artifact or concise fresh output | PASS/FAIL/NOT_RUN | verified scope | unverified scope | limitations
정상 및 의도된 결함이 검출되는 경우를 함께 포함. 자동 생성 로그를 실제 실행 로그로 위장 금지. Git blob/hash와 실행 파일이 일치하는지 가능한 확인.

## E. independent evaluation
eval_id | skill_id | task_id/train-select-holdout | model/runtime/effort/tool/input/budget | A/B/C condition hidden from judge | artifact hashes/links | knowledge opened | rubric and anchors | actual results | correctness/quality/cost/failure | evaluator and disagreements | regressions | limitations | accept/hold/rework.
A/B/C가 실제 가능한지 먼저 확인. 작성자 자기 판단이나 코드로 만든 점수를 독립 결과로 쓰지 않는다. 평가 결과가 없으면 상태 진전 금지.

## F. completion receipt
skill ID/path; baseline→head; changed files and rationale; preserved/removed canonical knowledge; gates G0..G7 each evidence; actual execution vs not run; blockers and risk; prior/new routing and install; reviewer/acceptance rationale; rollback revision; next action; queue update.
배치 보고: 직접 대상/보존 대상/신규 별 audit/research/implementation/runtime/effect/accepted 및 blockers. 기존 전수 처리 수를 수락 수로 재사용하지 않는다. 안전한 범위에서 대규모 작업을 계속 이어갈 수 있도록 다음 패킷/미결정/충돌을 남긴다.
