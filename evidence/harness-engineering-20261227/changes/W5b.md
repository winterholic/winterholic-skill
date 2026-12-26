# W5b 변경 기록 (도메인 hub 작성자 B + 이론·사례, 2026-12-27)

## 파일별 변경

| 파일 | 구분 | 사유 |
|---|---|---|
| references/10-domains/observability.md | 신규 | 관측 대상 목록, Claude Code OTel 이벤트·trace beta·redaction, OTel GenAI semconv(Development, gen_ai.skill.*), 로그 노출≠관측, 관측→개선 루프 |
| references/10-domains/reliability-recovery.md | 신규 | 실패 분류, 단일 층 재시도·백오프·멱등키, 하네스 강제 정지, 감독자 실패, git+진행 파일 재개, 인증 만료 12일·64,363회 사례 |
| references/10-domains/cost-performance.md | 신규 | 해결 과업당 비용, 2610.04433 토큰·비용 3~4배(preprint, ICLR 2027 제출), 캐시 단가, effort 재측정, 병렬·검증 오버헤드 |
| references/10-domains/trust-security.md | 신규 | lethal trifecta·Rule of Two·CaMeL·6패턴, deny rule 선행, 자율≠권한 확대, 스킬 공급망 26.1%·OR 2.12(초록), Grok Build 교차 hook 로드(V-R3 X11 정정 반영) |
| references/10-domains/harness-portability.md | 신규 | 원리/구현 분리, ~/.agents/skills 와 Claude Code 예외, AGENTS.md·CLAUDE.md 런타임별 병합 규칙, Codex description 미노출, 이중 로드·공급망 |
| references/10-domains/harness-lifecycle.md | 신규 | 도입·승격·강등·deprecation·제거·supersession 단계표, 모델 마이그레이션 절차, harness-induced forgetting, 기술부채 탐지, volatility |
| references/10-domains/self-evolving-harness.md | 신규 | 9단계 루프, RSIBench·AHE·DGM·ACE·judge 22%/11종, 3분할 holdout, 실패 즉시 규칙 추가 금지, Bayesian-Agent 링크 |
| references/07-llm-theory/harness-academic-literature-2026.md | 개정 | R4 주요 12편 요약표(목적·결과·한계·적용·적용 금지) 추가, V-R4 정정 2건 반영, 상반기 6편 압축, 날짜 캐비앳 2건 arXiv API 로 해소 |
| references/07-llm-theory/harness-structure-vs-prose.md | 개정 | "근거 3편으로 확장" 절(RSIBench, 2610.06191, ARCBench) + 비가산성 독립 재현 + 반례 조건 |
| references/07-llm-theory/context-rot-length-vs-performance.md | 개정 | 최신 모델 재검토 노트(경쟁 정보 결과는 3B 이하 한정, 1M 모델 compaction 규칙 손실), 깨진 링크 function-calling-prompt-design 교체, "(예정)" 제거 |
| references/07-llm-theory/prompt-evaluation-methodology.md | 개정 | 자기선호 블라인드 약화·"내 것" 라벨 효과(C-19~C-21), 위치 편향 양 순서 집계, volume 원칙과 운영 judge 포착률 긴장 |
| references/06-case-studies/user-harness-failure-patterns-2026.md | 신규 | R7 공개용 일반화 버전만 근거로 11유형을 7필드로 분리, 수치는 자기보고 명시, "치케"는 자료 없음 기록 |
| references/06-case-studies/caveman-evolution.md | 역사보존 | 깨진 위키 링크 수정, status historical(현재 미등록 스킬, 2026-05 점수) |
| references/06-case-studies/systematic-debugging-evolution.md | 역사보존 | 깨진 위키 링크 수정, status historical |
| references/06-case-studies/verification-evolution.md | 역사보존 | 깨진 위키 링크 수정, 승격 링크를 enforcement-placement-and-promotion 으로, status historical |
| references/99-sources/fable-5-2-harness-review-anthropic-2026-12-27.md | 신규 | Fable 5.2 가이드 재검토 7항목·effort 원문 발췌 |
| references/99-sources/harness-engineering-codex-openai-2026-12-27.md | 신규 | OpenAI Harness engineering 원문 발췌 |
| references/99-sources/rethinking-claude-code-best-practices-claude-dev-2026-12-27.md | 신규 | Claude Code 12-16 블로그 원문 발췌(never/always "is still up to the model", deny rule 선행) |
| references/99-sources/hook-events-claude-code-docs-2026-05-26.md | 개정(verification_note) | 29개 → 현행 35개 정정 |
| references/99-sources/antigravity-docs-skills-workflows-context-2026-10-16.md | 개정(verification_note) | 10-19 workflows 종료 → deprecated 지만 동작, ~/.agents/skills 는 CLI 1.5.16 이후 전역 경로 |

구조 검사: `python3 scripts/check_structure.py` 결과 이 작업 파일의 FAIL 0(전체 FAIL 1건은 10-domains/_README.md 의 `[[slug]]`, 다른 작성자 소유).

## 남은 미해결 문제
1. 공유 스킬 원천: 과제는 "~/.agents/skills 를 공유 원천"으로 적었지만, 로컬 관찰(2026-12-27)상 이 셋업은 `~/.claude/skills` 가 정본이고 `~/.agents/skills` 는 대부분 심링크다(33개 중 27개 링크, caveman 등 실디렉터리 일부). hub 에는 "정본은 한 곳, Claude Code 는 .agents/ 를 읽지 않으므로 어느 방향이든 어댑터 필요"로 썼다. 정본 방향은 사용자 결정 사항.
2. 64,363회 수치는 R7 공개용 절에 "6만 회 이상"으로만 있고 정확값은 과제 지시문에서 가져왔다. 원 기록 대조는 하지 않았다.
3. 99-sources/hook-events-claude-code-docs-2026-05-26 는 R1b 가 "새 12-27 백업 신설 후 superseded"를 권했지만, 이번 범위(새 스냅샷 2~4개)에서는 hook 목록 스냅샷을 만들지 않고 verification_note 만 달았다. 현행 목록 정본은 09-runtime-profiles/claude-code 에 의존한다.
4. 99-sources/antigravity-docs-rules-hooks-subagents-mcp-permissions-2026-10-16 은 재대조하지 않았다(R1b: 재수집 필요).
5. handoff-evolution 은 R1b 판정상 역사보존이지만 깨진 링크가 없어 손대지 않았다.
6. 07-llm-theory/context-engineering-principles, function-calling-tool-design 은 개정하지 않았다. AT-AT(2610.34679, 실패 반환 메시지 개선)를 function-calling-tool-design 에 연결할 여지가 있다(현재는 academic-literature 표에만 있음).
7. Claude Code `skill_activated` 도입 버전, Claude Code 의 gen_ai.skill.* 방출 여부, DGM objective hacking 본문 세부는 미확인 그대로다.
8. INDEX 등재가 필요하다(아래 표). 현재 새 hub 와 사례 파일은 index-indirect-only 경고 상태다.

## INDEX 등재 제안

| 파일 | 사용자 질문 키워드 | 핵심 한 줄 |
|---|---|---|
| 10-domains/observability | OTel, 텔레메트리, trace, 스킬 발동 측정, 로그는 많은데 몰랐다, 대시보드 | 로그 노출은 관측이 아니다. 실패 분류 축에 맞춰 모으고 임계·담당자를 붙여 같은 지표로 재측정할 때만 결정으로 이어진다 |
| 10-domains/reliability-recovery | 재시도, 백오프, 무한 루프, 감독 에이전트, 세션 복구, 중복 실행 | 실패를 일시·영구·사람 개입으로 먼저 가르고, 재시도는 한 층에서 예산 안에서, 예산이 끝나면 blocked 로 멈춘다 |
| 10-domains/cost-performance | 비용, 토큰, 캐시 적중, effort, 모델 라우팅, 병렬 효율 | 비용 절감은 성공률과 한 표에서, 기준은 해결 과업당 비용. 성숙한 하네스 간 차이는 정확도보다 토큰 |
| 10-domains/trust-security | 권한, auto mode, deny rule, prompt injection, 스킬 공급망, 교차 런타임 hook | 보안은 능력 조합 제한 설계. 되돌릴 수 없는 일은 deny·sandbox·hook 으로, 자율 확대는 권한 확대가 아니다 |
| 10-domains/harness-portability | AGENTS.md, CLAUDE.md, ~/.agents/skills, Codex, Grok Build, 이식 | 원리는 옮기고 구현은 런타임마다 붙인다. 문제는 도달 경로에서 이중 로드·공급망으로 옮겨 갔다 |
| 10-domains/harness-lifecycle | 언제 빼나, deprecated, 모델 마이그레이션, 회귀, 기술부채, 낡은 지시 | 하네스는 관리 대상 소프트웨어. 부품마다 담당 가정·재검증 트리거·회귀 테스트·퇴장 조건을 둔다 |
| 10-domains/self-evolving-harness | 자동 개선, 실패마다 규칙 추가, 메모리 자동, LLM judge, holdout, 롤백 | 후보 생성자는 채점기와 holdout 을 못 보게, 실패 한 건마다 규칙을 더하지 말고, 자기 권한은 검증 없이 못 바꾸게 |
| 06-case-studies/user-harness-failure-patterns-2026 | 조기 종료, 계속 재촉, 감독 중단, 인증 만료, 가짜 완료, 규칙 과잉 | 1인 운영 하네스의 실패 11유형. 효과는 문구가 아니라 상태 머신·관측 이벤트 완료·자원 네임스페이스에서 났다 |
| 07-llm-theory/harness-academic-literature-2026 | 논문, 학술 근거, ablation, 하네스 효과, preprint | 컴포넌트 이득은 조건부·비가산적이고 성숙 하네스 간 차이는 주로 토큰. 전부 preprint |
| 99-sources/fable-5-2-harness-review-anthropic-2026-12-27 | Fable 5.2 마이그레이션, 재검토 7항목 원문 | 이전 모델용 지시 재검토 7종과 effort 보정 원문 |
| 99-sources/harness-engineering-codex-openai-2026-12-27 | OpenAI harness engineering 원문, AGENTS.md 100줄 | 지도형 AGENTS.md·린트 수정 지시·doc-gardening 원문 |
| 99-sources/rethinking-claude-code-best-practices-claude-dev-2026-12-27 | Claude Code 모범사례 12월, never/always, deny rule | "프롬프트에서 셋업으로", never/always 는 결국 모델 재량, deny rule 선행 원문 |
