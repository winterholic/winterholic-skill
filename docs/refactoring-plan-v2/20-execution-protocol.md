# 대규모 작업 실행·감독·진척 관리 프로토콜

본 계획은 기존 254개 검토 + 신규 12개 검토(하네스 1 제외)의 대규모 프로그램이다. 목적은 계획대로 파일을 만드는 것이 아니라 분야별 전문성을 실제 개선하는 것. [공통 품질 계약](01-quality-contract.md), [로드맵](10-execution-roadmap.md), [신규 계획](12-new-skills-plan.md)의 실행 상세.

## 1. 실행 순서와 작업 소유권

기준 SHA 동결→원문 감사→연구→지식 지도/평가 설계→구현→정적 검증→효과 평가→독립 감사→보완/수락. 스킬별 독립 작업은 묶음/분야별 병렬 가능. 공통 정본·라우터·README·설치 mapping은 단일 통합 담당자가 소유. 한 브랜치/작업 트리에서 같은 파일을 여러 담당자가 동시에 덮지 않게 write-set을 사전 등록. 작업 범위 내 작은 변경은 추가 승인 없이 진행하되 삭제/통합·외부 공개·권한 확대·하네스 수정 금지. 권한/도구가 없으면 실행한 척하지 않는다.

대형 작업에서는 감독 역할을 분리하고 지원되는 실제 에이전트 환경에서만 별도 에이전트를 호출. 감독은 일정 주기로 큐의 실제 상태, 파일 변경·실행 로그/작업 heartbeat, 차단/중단·미실측·잘못된 완료를 확인. 죽은 작업은 체크포인트에서 재개하고 무한 반복을 방지한다. 감독이 없으면 메인 에이전트가 같은 책임을 수행한다. 백그라운드 작업을 자동 보장하지 않는다.

## 2. 큐 스키마 및 상태 기계

초기 정본: inventory.tsv (기존 기준선), new-skills-inventory.tsv (신규 후보), 21-skill-work-queue.tsv (실행 계약). status 파일은 추가 작업 시 갱신하되 기준선 원본은 유지.
task: id, skill_path, family, type, wave, priority, owner, write_set, dependencies, baseline_sha, status, last_checkpoint, attempt, evidence_refs, blocker, next_action, updated_at, accepted_by, rollback_ref.
상태:
- PLANNED/NOT_AUDITED → AUDITED → RESEARCHED → DESIGNED → IMPLEMENTED → STATIC_VERIFIED → EFFECT_EVALUATED → REVIEWED → ACCEPTED.
- RETAINED (기존 유지, 증거 필수), EXCLUDED, BLOCKED, VERIFICATION_PENDING, REJECTED, MERGE_PROPOSED (승인/의존 검토 전 삭제 금지).
- 외부 원본은 UPSTREAM_RETAINED/UPDATED의 세부 결과를 ACCEPTED 사유로 남길 수 있음.
각 전환은 새 evidence를 요구. 예: 파일 작성만 하면 IMPLEMENTED, 컴파일/구조 검사는 STATIC_VERIFIED, 실제 A/B/C 결과가 있으면 EFFECT_EVALUATED. 독립 검토와 수락 게이트를 통과하기 전 완료 아님. 없는 실측이나 도구 부재는 BLOCKED 또는 VERIFICATION_PENDING. 상태를 강제로 올리지 않는다.

## 3. 작업 패킷과 체크리스트

각 스킬별 [작업 패킷](22-knowledge-workpacks.md)과 [스킬군 상세](README.md)를 읽은 뒤 아래 산출물을 구체화.
- A 감사: 현행 파일/줄·references/scripts/assets·라우터·설치 경로·외부 권리, KEEP/UPDATE/EXPAND 등과 미확인.
- B 연구: 도메인 질문/원전/주장/반례·실물, source/claim/case registry, 적용/전이·빈칸.
- C 설계: 주된 유형·책임/경계·지식 map·로딩 경로·지침/품질·반례·평가 설계(독립/holdout 분리).
- D 구현: 필요 문서/스크립트/에셋/실행 fixture, 출처와 라이선스, 참조/INDEX/정본. 대량 템플릿 복제 금지.
- E 검증: 정적 검사 fresh output, 라우팅/동작/실물/실측, baseline A/B/C, 비용/미실행/회귀.
- F 독립 감사: 증거·결과물·기존 장점·목표 적합성·실패 원인, 필요하면 보완. 최종 수락 및 rollback.
구체적 작업 단위는 한 스킬의 책임을 평가 가능한 수준으로 완주할 만큼 크되, 공유 정본·런타임 의존성을 무시하지 않는다. 사용자가 원하지 않는 반복 승인/PR 쪼개기를 피한다.

## 4. 중단·재개 및 오류 정책

작업 전 baseline commit/환경/권한 확인. 각 단계 끝에 실제 작업 로그/아티팩트 경로/남은 일/차단 이유를 저장. 잠금 충돌/경로 변경/환경 장애/도구 실패는 원인 확인 후 재시도; 같은 실패가 반복되면 다른 독립 작업 진행, blocker와 재개 조건 기록. 신규 scope 확대는 이유/비용/의존/제안 상태로 기록하고 계획 목표를 임의 변경하지 않는다. main의 동시 변경은 최신 head 확인 후 안전하게 통합; force push 금지. 실패 결과는 삭제하지 말고 증거화. 공개 저장소에는 비밀·사용자 데이터·개인 프로젝트 원본·재배포 금지 자료 미포함.

## 5. 진행 보고

기존 검토 254 / 신규 검토 12 / 제외 1 각각의 상태 분포. 완료율은 ACCEPTED 및 근거 있는 RETAINED 등의 disposition을 명확히 분리하여 보고. 연구/구현/검증/수락 카운트 각각 표시. 블로커·미실측·회귀·실패 및 실제 개선된 판단/실물을 함께 제시. 참고자료/문서 수/토큰만으로 진행률을 만들지 않는다. 같은 체크리스트가 여러 단계에 있어도 이중 완료 집계 금지. 감독/통합 역할은 기존 기준선과 새 큐의 path/ID coverage, 중복·누락, 하네스 무변경을 확인.

## 6. 릴리스 준비

수락된 새 스킬만 라우터/설치 카탈로그 등록. 유지/통합/보류는 의존성을 재확인하고 기존 이름/경로와 호환성 유지 또는 사용자 승인된 migration. 스킬군별 라우팅/설치/공유 지식·다른 런타임·부정 발화/복합 과제를 확인. 전체 Git diff/라이선스/개인정보/보안/실제 평가 증거 감사. 계획과 구현 완료를 분리. 최종 release decision은 별도 사용자 권한/승인을 따른다.
