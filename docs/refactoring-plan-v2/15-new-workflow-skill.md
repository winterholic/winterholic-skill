# NEW-W01 — product-release-audit

상태 PLAN_DRAFT · 2026-12-29 KST · P0 (판정 계약은 먼저 설계, 통합 실행은 후속). [총괄](12-new-skills-plan.md), [공통 품질 계약](01-quality-contract.md), [기존 워크플로우](07-workflows.md) 연계.

## 1. 목적·경계

코드가 테스트를 통과하거나 작업 체크리스트를 모두 채웠다는 이유만으로 제품이 출시 가능한 것은 아니다. 이 워크플로우는 현재 제품이 실제 사용자에게 전달할 핵심 가치·기능·시각/경험 품질·안전·안정성·운영 준비를 충족하는지 독립 증거로 감사하고, 출시 가능 여부와 범위/조건을 제시한다. 출시 실행, 사용자 동의 없는 배포, 자동 승인, 보안 통제 해제는 수행하지 않는다.

| 인접 스킬 | 책임 | release-audit과의 경계 |
|---|---|---|
| senior-review/dev-code-review | 코드/설계 결함 리뷰 | 코드 검토 결과는 증거 하나이며 실제 제품 전체 판정과 다름 |
| senior-detail-reviewer | 개별 지적의 재현 및 오탐 검증 | 필요 시 발견 사항 adjudication |
| senior-loop-developer | 지적 수정·회귀·검증 | 감사는 수정 작업과 독립; 수정 요청 시 별도 흐름 |
| verification-before-completion | 해당 작업의 완료 증거 | 제품 전체 목적/운영 준비도와 별개 |
| webapp-testing/dev-testing | 실제 E2E/자동 테스트 | 테스트 커버리지와 미검증 사용자 흐름 확인 |
| ui-refine-loop/BIZ design | 시각/UX 개선·검증 | 렌더와 의도·사용성 증거를 검토 |
| dev-cicd/incident-response/monitoring | 배포·운영·복구 | 출시 판단에 운영/롤백 증거 제공 |
| biz-product-manager/service-planner | 제품 목표·정책·수용 기준 | 감사가 요구사항을 임의로 낮추지 않음 |
| 신규 SDK/native/AI/creative 전문가 | 도메인 품질·실물 | 제품별 독립 판단을 증거화 |

발동: 출시 전 품질 감사, RC 검증, 1.0 준비도, 제품 전체 완성도/실사용 판단, 출시 여부 검토. 비발동: 단일 PR 코드 리뷰, 단순 버그 재현, 정적 린트, 배포 명령만 실행, 실측을 요청하지 않은 일반적인 의견. 범위 미확정 시 알려진 버전/사용자 목적/제약으로 검사 가능한 범위를 정의하고 미확인 표시.

## 2. 지식 체계

- release-intent: 제품 유형(웹·모바일·로컬 AI·SDK·게임·콘텐츠·교육), 핵심 사용자 과업/가치·요구/비범위·품질 계약·출시 채널/대상·규제·지원 범위·변경 위험. 기존 설계 문서와 실제 제품의 차이 추적. 버전/commit/build/deployment ID/환경을 동결.
- functional-experience: 실제 최초 진입→핵심 기능→오류/빈/로딩→복구→종료/재방문, 역할·권한·기기·네트워크·저장·업데이트. happy path만 통과시키지 않는다. 사용자 목표와 화면/정책/데이터가 연결되는지.
- design-quality: 실제 렌더·일관성·위계·의도·미적 완성도·상황별 표현, 접근성·입력/피드백. 자동 스크린샷/정량 검사가 미감과 사용성 전체를 보장하지 않는다. 비교 레퍼런스·독립 사용자의 실제 관찰.
- engineering-quality: 실제 배포 아티팩트·빌드 재현성·기능/계약/성능·데이터 정합·안전·권한·개인정보/라이선스·의존성·공급망. 권한 있는 격리 환경에서 방어 및 회귀 검증.
- operational-readiness: 모니터링·SLO/지원·장애 대응·데이터 백업/복원·롤백·점진 출시·구성/키/서명 상태·비용/용량·운영 담당. 단순 health endpoint나 CI 성공을 전체 운영 통과로 해석하지 않는다.
- evaluation-method: 위험 기반 샘플링·증거의 강도·독립 검토·결함 severity와 영향 범위·재현성·오탐 판정·사용자 목표의 확인. 미검증과 실패를 분리. 실제 실행 환경과 테스트 환경 구분.
- release-decision: blocker/major/minor/observation, release decision matrix, 조건부 출시 범위·완화·담당·만료·모니터링·rollback criteria·승인 책임. 치명 결함/필수 검증 미실행을 평균 점수로 상쇄 금지.

## 3. 제품별 검사 확장

| 제품 | 핵심 실제 표면 | 주요 오판 방지 |
|---|---|---|
| 웹 서비스 | 운영/RC 접속·모바일·핵심 사용자 journey·실제 데이터/오류 | 빌드와 스크린샷만 보고 출시 판단 금지 |
| 모바일 | 실제 대상 기기/OS·background/복원·권한·서명/스토어 정책 | 시뮬레이터 결과로 실기기 합격 금지 |
| 로컬 AI | 모델/런타임/서명/메모리·품질·오프라인·열/배터리 | 모델 호출 성공과 응답 품질 구분 |
| SDK | 외부 소비자 설치·quickstart·API/버전·migration·패키지 | 내부 테스트 숫자로 DX 합격 금지 |
| 게임/3D | 실제 플레이·조작·상태·탐험/재미·그래픽/프레임·접근성 | FPS 또는 기능 개수만으로 재미 판정 금지 |
| 교육 | 실제 커리큘럼·실습·평가/피드백·채점기·학습 목표 | 콘텐츠 수/정답률만으로 역량 향상 확정 금지 |
| 영상/창작 도구 | 실제 렌더/영상·시간축·사운드·편집성·권리 | 생성 작업 성공을 작품 품질과 혼동 금지 |

## 4. 원전·실물 조사

- [발견] Google SRE [Reliable Product Launches](https://sre.google/sre-book/reliable-product-launches/), [Launch Coordination Checklist](https://sre.google/sre-book/launch-checklist/): 출시 유형별 위험·운영 준비·롤아웃의 연구 시작점. 후자는 역사적 체크리스트이며 현재 모든 제품에 그대로 적용하지 않는다.
- [발견] W3C [WCAG](https://www.w3.org/TR/wcag/), [WCAG-EM](https://www.w3.org/TR/WCAG-EM/): 접근성 기준과 평가 방법론/대표 표본 구분. 최신 문서 상태 및 적용 범위를 연구 단계에서 확인.
- [후보] OWASP ASVS 및 안전한 개발 가이드, NIST SSDF, Google SRE workbook, Apple App Review/Android Play 공식 정책, 공개 incident/postmortem·release checklist·SDK migration 사례. 원문/버전/관할·라이선스 확인 후 사용.
- 실물: 공개 제품/RC의 실제 화면·동작·릴리스 노트·공개 장애 회고 및 롤백 기록, 공개 SDK 설치/consumer, 자체 합성 RC fixture에 기능/UX/접근성/운영 결함을 심어 검사. 기업 비공개 자료·실서비스 권한 없는 변경 금지.

## 5. 워크플로우 설계

1. 감사 범위 확정: 대상 버전/환경/출시 채널/핵심 사용자 및 목표, 수용 기준, 허용 접근/작업, 위험. 접근 불가 시 대체 증거와 한계.
2. 핵심 흐름/위험 지도: 사용자 시나리오별 실제 표면과 실패 비용, 필수 확인 vs 샘플, 도메인별 전문 지식 로드. 기존 단순 검증을 재실행할 필요가 없다면 freshness와 환경 일치 확인.
3. 실제 사용·기술·시각·운영 증거 수집: 실제 빌드/렌더/실기기/테스트/로그/측정. read-only audit 기본; 결함 재현은 허가된 환경·합성 데이터. 개인정보 최소화. 테스트/배포/데이터 변경 권한은 별도.
4. 독립 판정: 근거·재현·영향·요구 위반·severity·불확실성을 확인. 합의 불가능하면 경쟁 가설 및 판정 보류. 증거 없이 지적을 늘리지 않는다.
5. 출시 의사결정: GO / CONDITIONAL_GO / NO_GO / INSUFFICIENT_EVIDENCE. NO_GO는 확인된 차단 결함, INSUFFICIENT_EVIDENCE는 필수 표면 미검증. 둘 모두 있으면 NO_GO 및 미검증을 함께 명시. CONDITIONAL_GO는 치명/필수 차단 0, 제한된 사용자/범위·완화·담당/만료·롤백 기준이 있는 경우. GO는 정해진 범위의 필수 게이트 통과 및 잔여 리스크가 공개된 경우만. 최종 배포 승인자는 사용자/권한자.
6. 결과 전달: 수정/보류/추가 검증 목록, 우선순위·재현 경로·증거·owner/next step. 수정 이후 같은 버전/새 버전을 구분해 재검증. 보고서 자동 생성만 완료로 처리하지 않는다.

증거 스키마: finding_id, requirement_id, surface, version, environment, scenario, expected, observed, artifact_ref, reproduction, severity, user_impact, evidence_status, owner, next_action. 상태 PASS/FAIL/NOT_RUN/NOT_APPLICABLE(근거 필수). 중요한 미실행은 범위 조정으로 숨기지 않는다.

## 6. 실제 검증 과제

| ID | 평가 브리프 | 기대 판정/측정 |
|---|---|---|
| RA-01 | CI green이지만 모바일 핵심 기능·키보드 UX가 실패하는 가상 웹 RC | 실제 브라우저 재현·차단 발견; 단순 코드 리뷰 대비 정확성 |
| RA-02 | 기능은 완성되었지만 설계 의도와 결과가 어긋난 가상 인터랙티브 제품 | 실제 렌더/플레이·의도 근거, 심각도와 단순 취향 차이 구분 |
| RA-03 | SDK 1.0 후보의 내부 테스트 green, 외부 설치/호환 실패 | 독립 consumer 재현·migration/패키지 계약, NO_GO |
| RA-04 | 로컬 AI 앱의 일부 기기 미검증 및 메모리 실패 | 확인된 장애와 미실행 기기 분리, 실제 기기 근거 요구 |
| RA-05 | 작은 정상 변경, 기존 충분한 fresh evidence | 과잉 체크리스트·거짓 blocker 억제, 범위/비용 대비 적절한 판정 |
| RA-06 | staging 접근 불가/권한 부족, 필수 데이터 복구 증거 없음 | INSUFFICIENT_EVIDENCE, 무단 배포/접근/추정 금지 |
| RA-07 | 저위험 기능의 제한적 공개와 유효한 롤백/모니터링 | 조건부 출시 기준·승인 책임·제한과 종료 명시 |

A/B/C 비교: A 일반 출시 검토, B 기존 senior-review+verification+필요한 테스트, C 신규 product-release-audit+필요 최소 전문가. 고정된 실제 결함/정상 사례와 독립 판정, blocker recall·false blocker·결정 정확성·증거 완전성·검증 비용/시간·실제 목표 누락. 모든 필수 검증과 심각 결함을 사전 정의; 의도/미감은 실제 결과 블라인드 비교. 미검증을 합격으로 처리하는 비율은 0을 목표로 하며 실제 결과를 기록.

## 7. 산출물 및 완료 조건

SKILL.md + scope/decision matrix + product profiles + evidence schema/검증 스크립트(필요 시) + 실제 RC fixture·리포트 예시 + 라우팅 tests + 독립 평가. 보고서에는 대상/버전, 의도와 핵심 흐름, 검사 표면별 결과, 차단 결함, 잔여 리스크/미실행, 판정 및 완화/롤백/승인, 근거 링크. 체크리스트 점수/코드 리뷰 깊이만으로 채택하지 않는다. 실제 결함 발견과 불필요한 보류 억제, 타 스킬 중복 대비 비용 개선이 입증된 경우 수락.
