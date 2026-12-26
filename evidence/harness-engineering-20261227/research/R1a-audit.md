# R1a — Repository Audit: references 01-fundamentals · 02-components · 03-patterns

감사일 2026-12-27 · 감사자 Repository Auditor A · 대상: `~/development/he-nextgen-20261227/skills/harness-engineering/references/{01,02,03}-*` 전 40개 파일(01: 11 · 02: 14 · 03: 15). 과제 문구의 "약 43개"와 달리 실제 파일은 40개다. 스킬 파일은 수정하지 않았다.

## 요약(10줄 이내)
1. 40개 파일이 모두 INDEX.md에서 링크된다(grep 확인). 다만 다른 reference에서 들어오는 링크가 0개인 고립 파일이 4개 있다(skills-api-hosted, context-preselection-repomap, multi-agent-what-works, tool-definition-cost). 깨진 wikilink는 3개 파일에 5개다.
2. 가장 큰 결함은 2026-05-26에 쓴 "핵심 컴포넌트·패턴" 파일들이다(skills, subagents, memory, context-reset, skill-description-tuning, research-methodology). 이후 라운드에서 찾은 반증이 신규 파일이나 경고 한 줄로만 남았고, 본문은 지금도 구버전 사실을 정본처럼 말한다.
3. "pushy description"은 "사용자 운영 관행"으로 표기돼 있지만 실제 출처는 Anthropic 공식 skill-creator 플러그인 본문이다(C4). 그런데 공식 prompting 문서는 Opus 4.5 이후 모델에서 공격적 문구가 overtrigger를 낳는다고 경고한다(C6). Anthropic 공식 출처끼리 상충하고, 스킬은 둘 중 어느 쪽도 정확히 기록하지 않았다.
4. context-reset 권고는 Sonnet 4.5의 context anxiety에 기대고 있다. 공식 문서 기준으로 context awareness가 있는 모델은 Sonnet 4.5와 Haiku 4.5뿐이다(C7). 원 글도 Opus 4.5에서 reset을, Opus 4.6에서 sprint를 뺐다(C1).
5. generator-evaluator 파일은 "모델과 무관하게 유효하다"고 쓰지만, 원문은 "현재 모델이 혼자 안정적으로 못 하는 작업일 때만 비용 값을 한다"는 조건부 서술이다(C1).
6. 모델 세대가 낡았다. 스킬은 Fable 5·Opus 5·Sonnet 5에서 멈췄는데, 현행 공식 lineup은 Fable 5.2·Opus 5.6·Sonnet 5.6·Haiku 5.5다(C10). Fable 5.2 가이드의 "누적된 주의 문구 정리", "never는 절대 규칙으로 읽힘", "상시 위임 지시 재검토"는 반영된 곳이 하나도 없다(C9).
7. Claude Code 스킬 사실이 바뀌었다. 리스팅 절단 한도는 description+when_to_use 합계 1,536자이고, frontmatter 필드는 20종이다(C3). 스킬 파일들은 아직 "1024자 hard limit, 필드 2개"를 정본으로 쓴다.
8. 판정 분포: 유지 8 · 부분개정 15 · 전면개정 6 · 통합 5(그중 canonical 1) · 역사보존 2 · 신규로대체 1 · 외부검증필요 3. 합계 40건이다.

## 감사 표
열 약어: Fresh=Freshness(추가일/최종 손질), Acc=Accuracy, Gen=Generalizability, Rel=Relevance(H/M/L), Red=Redundancy, Disc=Discoverability(INDEX 링크 수 / 다른 reference의 inbound wikilink 수, 2026-12-27 grep), Act=Actionability(H/M/L), EvQ=Evidence Quality, RT=Runtime 종속, Mdl=Model 종속.

### 01-fundamentals
| 파일 | 크기(B) | Fresh | Acc(의심점) | Gen | Rel | Red | Disc | Act | EvQ | RT | Mdl | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-standard-components | 3817 | 05-26, 7개월 미갱신 | "Design Primitives 11개"라고 하면서 목록은 12항목(C12). revision_note의 정정 논리도 목록과 맞지 않음 | 커뮤니티 큐레이션 1개를 "업계 수렴"으로 표현 | M | harness-concept(인용 2개 동일), claude-code-7-components | 1 / 3 | M | Community(OSS list) | 없음 | 없음 | 외부검증필요 | 개수 자기모순. 리포 현행 구조 재확인이 먼저다 |
| 2026-06-claude-code-updates | 6471 | 07-07, 08-26 경고 삽입 | "5단계 캡"은 현행 아님(경고 있음). Sonnet 5 tokenizer +30%는 미확인 | 함의 1번 "1M이면 reset 필요성 감소"는 1M→200K 강제 스위치(07-08 §6)와 긴장 | L | 07-08·11 다이제스트 | 1 / 5 | L | Official doc(whats-new full) | CC v2.1.158–193 | Sonnet 5, Opus 4.7/4.8 | 역사보존 | 시점 스냅샷. 함의 절은 결정 근거로 쓰지 않는다 |
| 2026-07-08-claude-code-updates | 10643 | 08-25 | 버전 태깅 18건 중 8건 오귀속 이력, 전수 대조는 아님. 로컬 v2.1.220이라 동작 확인 없음 | — | M | 06·11 다이제스트, subagent-context-inheritance | 1 / 6 | M | Official changelog(요약모델 경유 + grep 대조) | CC v2.1.212–239 | Todo 제거는 Opus 4.8·Sonnet 5·Fable 5·Mythos 5 이후 | 역사보존 | Todo 제거, 1M→200K 스위치, 스킬 공급망 항목만 현행 재확인 뒤 canonical 사실표로 옮긴다 |
| 2026-11-claude-code-updates | 8644 | 11-18 | 스킬 compaction 5,000/25,000은 공식 docs와 일치(C2). 단 L317이 "백그라운드 체인 5단계 캡"을 08-26 정정 없이 다시 적음 | — | H | skills, progressive-disclosure, 06 다이제스트 | 1 / 1 | H | Official doc(수집본 경유, 표 소실) | CC Week30–37, v2.1.248 | 없음 | 부분개정 | 5단계 캡 재기재를 지우고, 스킬 수명주기 규칙을 skills·PD로 승격한다 |
| 2026-trends | 6560 | 05-26 | ① "pushy = 사용자 운영 관행"은 오귀속(C4). ⑤ reset 서사는 Sonnet 4.5 한정. Plugin·MCP 수치 다수 확인 필요 | ⑥ commodity 서사는 커뮤니티 의견 | L | harness-concept, generator-evaluator, context-reset | 1 / 4 | L | Official과 보도 혼합 | — | Sonnet 4.5·Opus 4.5 | 신규로대체 | 2026-05 시점 트렌드다. 2026-12 트렌드 문서로 대체하고 원본은 역사보존 |
| antigravity-harness-architecture | 9589 | 10-16 | spec_verified와 local_observed 표기가 섞임. 출처에 홈 절대경로가 하드코딩돼 있음 | — | M(Antigravity 사용 시) | antigravity 3종 | 1 / 4 (SKILL 1) | M | Official doc + 로컬 내장 문서 | agy 1.4.0 | 원칙상 무관 | 외부검증필요 | 2.5개월 경과. agy 버전과 5계층 우선순위 재확인 필요 |
| claude-code-7-components | 4166 | 05-26 | ⑦에 TaskCreate/TaskList가 있지만 신모델에선 기본 제거됨(v2.1.233). hooks "~29개"는 이후 DirectoryAdded 추가로 미확인. rules·permissions·output style·cross-session 축이 빠짐 | 사용자 셋업 분류(정직 표기) | M | 12-standard | 1 / 3 | M | Internal | CC 2026-05 | Todo 제거가 모델 종속 | 부분개정 | 컴포넌트 목록과 매핑표가 2026-12 런타임과 어긋난다 |
| fable-5-harness-implications | 3129 | 07-07 | "map is not the territory"는 스니펫. 게재일 07-03/07-06 불일치 | Fable 5 관찰. Fable 5.2 가이드가 더 구체적(C9) | H | skills-in-practice, iron-laws | 1 / 3 | M | Official blog | — | Fable 5 | 부분개정 | Fable 5.1/5.2·Opus 5.x 거동(누적 주의, never 절대화, 과위임)으로 넓힌다. 아니면 model-behavior 문서로 통합 |
| harness-concept | 4534 | 05-26 | verbatim 확인 이력 있음. 내부 코인 "loop and a dream" 표기도 정직 | commodity 명제는 의견 | M | 2026-trends, 12-standard | 1 / 4 | L | Community/blog | — | — | 유지 | 시간에 덜 민감한 개념 정의. "업그레이드 관성" 항목에 stress-test 링크만 추가 |
| mcp-spec-2026-07-28 | 4618 | 08-25 | changelog는 full, SEP 개별 문서는 미열람. 이후 리비전 여부 미확인 | — | H | mcp | 1 / 3 | H | Official spec changelog | MCP 2026-07-28 | — | 통합 | mcp.md와 합쳐 MCP canonical 하나로 만든다. SEP-2640 skills extension도 같이 |
| prompt-vs-context-vs-harness | 3771 | 05-26 | 공식 인용 확인 이력 | — | M | harness-concept | 1 / 2 | M | Official eng + blog | — | — | 유지 | 시간 무관 개념 |

### 02-components
| 파일 | 크기(B) | Fresh | Acc(의심점) | Gen | Rel | Red | Disc | Act | EvQ | RT | Mdl | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| antigravity-rules-and-hooks | 14933 | 10-16 | 웹과 로컬 문서 불일치를 정직하게 병기. 예시 JSON과 출처에 홈 절대경로 | — | M | antigravity-architecture, rules, hooks | 2 / 4 | H(이전 체크리스트) | Official + local | agy 1.4.0 | — | 외부검증필요 | 버전 민감. Codex nearest-wins 비교 행도 재확인 필요 |
| antigravity-skills-and-workflows-migration | 10265 | 10-16 | "2026-10-19 종료 예정"은 이미 지난 날짜. 실제 종료 여부와 new workflows 명세는 미확인 | — | M | skills, PD | 2 / 4 | M | Official + local | agy | — | 부분개정 | 날짜 경계 절을 10-19 이후 사실로 갱신 |
| antigravity-subagents-mcp-permissions | 13561 | 10-16 | CC 대조표 4행이 사실과 다름. ① "CC 기본 fork 시 부모 대화 전체 상속": fork는 별도 타입이고 non-fork는 대화를 상속하지 않음 ② "CC 1회성 요약 후 종료": named 서브에이전트는 SendMessage로 resume 가능 ③ "CC 단일 CWD 공유": `isolation: "worktree"`가 있음 ④ "CC 허용 도구 리스트": CC도 deny/ask/allow 규칙을 씀(CC permissions 문서 재확인 필요). 근거는 subagent-context-inheritance 본문 | — | M | subagents | 2 / 3 | M | Official + local | agy 1.4.0 / CC | — | 부분개정 | 교차 하네스 대조표가 다른 reference와 모순된다 |
| claude-md | 3724 | 05-26 | "충돌 시 임의 선택"은 공식 확인. "캐시 hit라 매 턴 비용 거의 0"은 과단순. 서브에이전트마다 전 계층이 복제됨(subagent-context-inheritance). 200줄 기준, rules 분산, caution 누적(C9) 미반영 | — | H | rules, steering-mechanisms-official | 1 / 9 | M | Official doc | CC 2026-05 | — | 부분개정 | 이후 확인된 비용·크기 기준이 본문에 없다 |
| hook-handler-types | 6490 | 11-18 | 수집본 표 소실, partial을 정직하게 표기 | — | H | hooks | 1 / 2 | H | Official(수집본 경유) | CC | — | 부분개정 | 필드 표를 원문과 대조한 뒤 hooks와 합친다 |
| hooks | 4411 | 05-26 | "~29개"는 7개월 전 값. "judge hook은 공식 분류가 아닌 임의 표현이라 제거"라고 썼지만 지금은 prompt/agent 핸들러가 공식이다(hook-handler-types) | — | H | hook-handler-types | 1 / 12 (SKILL 5) | M | Official | CC 2026-05 | — | 부분개정 | 이벤트 목록 재확인. LLM 판단형 hook에 대한 과거 서술이 반전됐다 |
| mcp | 4703 | 05-26 + 08-26 경고 | 수치는 확인 필요가 다수. Skills vs MCP 표에 SEP-2640(MCP Skills)과 Tool Search 축 없음 | — | M | mcp-spec, tool-definition-cost | 2 / 7 | M | Official | — | — | 통합 | mcp-spec, tool-definition-cost와 합쳐 MCP canonical 하나로 |
| memory | 4071 | 05-26 partial | 사용자 경로가 현 셋업과 다른 구 경로로 하드코딩돼 있음. "Sonnet 4.5 reset 필수 / Opus 4.5 OK"를 다시 적음. CC 서브에이전트 `memory` 필드, `/memory`, 공식 caution 누적 경고(C9) 미반영 | — | H | context-reset, claude-md | 1 / 7 | M | Internal + Official 일부 | — | Sonnet 4.5/Opus 4.5 | 전면개정 | 2026-12 공식 가이드는 메모리를 "쌓이는 주의 문구의 원천"으로 다루는데, 이 파일은 그 축이 0이다 |
| plugins | 4530 | 05-26 | 마켓플레이스 카테고리는 시점 스냅샷. `plugin eval`, SHA-256 pinning, archive 소스(07-08 §8, 11 §2) 미반영 | — | M | 2026-trends | 2 / 5 | M | Official | CC | — | 부분개정 | 공급망 보안과 측정 도구 반영 |
| rules | 3803 | 07-07 | 공식 verbatim, 200줄 기준, v2.1.198 심링크 | — | H | claude-md, steering | 1 / 3 (SKILL 2) | H | Official full | CC ≥2.1.198 | — | 유지 | 정확하고 실행 가능. 스킬 `paths` 필드(C3)가 생겨 rules와 skill 경계 문장 1줄만 보강 |
| skills-api-hosted | 10069 | 08-25 | 대부분 본문 확인. 베타 헤더 불요는 검색 요약 경유 | — | M | skills | 1 / **0** | H | Official full | Claude API(code_execution_20260521) | code execution 호환 모델 | 유지 | 내용은 양호. 고립 파일이라 skills.md에서 링크해야 한다 |
| skills | 5291 | 05-26 + 11-18 포인터 | "API는 베타 헤더 3종 필요"는 skills-api-hosted와 상충. 1024자 hard limit은 API/spec 기준이고 CC 리스팅은 1,536자 절단(C3). frontmatter 필드 2개만 적었지만 CC는 20종(C3). pushy를 사용자 관행으로 오귀속(C4). "Anthropic 공식 분류로 확정" | — | H | progressive-disclosure(3단계 표 중복), skills-api-hosted, 2026-11 §1 | 1 / 17 (SKILL 13) | M | Official + Internal | CC 2026-05 | — | 전면개정 | 가장 많이 참조되는 컴포넌트인데 필드·한도·수명주기가 모두 구버전 |
| subagent-context-inheritance | 7813 | 08-25 | 본문 직접 확인. ultracode 면제 등 4개월 경과 | — | H | subagents | 1 / 6 | H | Official full | CC v2.1.206–232 | — | 통합(canonical) | subagents를 흡수하는 정본 후보 |
| subagents | 4751 | 05-26 + 경고 2회 | 본문은 "독립 컨텍스트, parent 히스토리 안 봄"이고 이를 경고 한 줄로만 덮음. Opus 4.6/5의 과위임 경고(C8), Fable 5.2의 상시 위임 지시 재검토(C9) 미반영. agent-teams 13개 명령은 사용자 셋업 | — | H | subagent-context-inheritance, multi-agent-what-works, orchestrator | 1 / 8 | M | Official + Internal | CC 2026-05 | — | 전면개정 | 본문과 경고가 모순된 채 공존한다. 신모델 과위임 축이 없다 |

### 03-patterns
| 파일 | 크기(B) | Fresh | Acc(의심점) | Gen | Rel | Red | Disc | Act | EvQ | RT | Mdl | 판정 | 사유 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| context-compaction-implementations | 8713 | 08-25 | OpenHands·SWE-agent 문서와 PR 본문 확인. 이슈는 스니펫만이라고 정직하게 표기 | OSS 2개로 축 구성 | M | harness-cost, context-reset | 1 / 2 | M | OSS impl | — | — | 부분개정 | SWE-agent식 history elide(이전 턴 편집)는 preserved thinking 모델에서 prefix check 실패나 thinking 무효화를 낳는다(C9). 이 경고가 없다 |
| context-preselection-repomap | 11760 | 08-26 | 코드 직접 열람. 수치 충돌도 명시(우수) | Aider 1개 구현 | M | — | 1 / **0** | M | OSS code | aider 버전 | — | 유지 | 고립 파일. compaction·tool-def 쪽에서 inbound 링크만 추가 |
| context-reset-vs-compaction | 5725 | 05-26 + 07-07 note | 핵심 한 줄에 "hash에" 오타. 결정 표가 Sonnet 4.5/Opus 4.5 축. context awareness는 Sonnet 4.5·Haiku 4.5만 공식 보유(C7). 공식 신규 권고 "새 창 vs compaction, 파일시스템에서 상태 재발견"(C7), Opus 4.6에서 sprint 제거(C1), 서버 compaction API, 스킬 재첨부 한도, 서브에이전트 경계 = compaction 경계가 모두 미통합 | Sonnet 4.5 관찰의 과잉 일반화 | H | memory, 2026-trends, harness-cost, compaction-impl | 2 / 9 | M | Official eng | — | Sonnet 4.5/Opus 4.5 | 전면개정 | 결정 축이 구모델 증상이다. "context lifecycle" canonical로 다시 쓴다 |
| generator-evaluator-separation | 6024 | 05-26 | verbatim은 정확(C1 재확인). 그러나 "모델과 무관하게 유효"라는 결론은 원문 조건 "현재 모델이 혼자 안정적으로 못 하는 작업일 때 비용 값을 한다"를 빠뜨림. 평가 시점이 sprint별에서 끝 1회로 바뀐 것(C1), 컨텍스트 비공유가 실질이라는 점(multi-agent-what-works), 라벨 위장(fake-multi-agent-verification) 미반영 | 과일반화 | H | multi-agent-what-works, two-instance, loop-engineering | 2 / 10 | M | Official eng | — | Sonnet 4.5→Opus 4.6 | 부분개정 | 조건부성, 비용, 진짜 독립 실행 검사를 추가한다 |
| harness-cost-measurement | 9417 | 08-25 | 쿡북 full. Systima는 메인 미열람. §7 "하네스가 해결 태스크당 토큰을 최대 40배 벌린다"는 08-26 정정("턴 캡 없는 특정 쌍, n=50")이 이 파일엔 미전파 | Systima 단일 실험으로 "fan-out이 한 번도 안 빨랐다"를 일반화 | H | compaction-impl, benchmark-score-credulity | 2 / 12 | H | Official cookbook + Industry + Preprint | API beta 헤더 | sonnet-4-6, Opus, Fable 5, Sonnet 4.5 | 부분개정 | 정정 미전파 1건. 모델 세대 표기 갱신 필요 |
| iron-laws-pattern | 3563 | 05-26 | 깨진 링크 2개(`components/hooks`, `anti-patterns/rule-over-enforcement`). Fable 5.2의 "never는 절대 규칙으로 읽힘, 누적 주의 정리"(C9)와 Opus 4.5+의 "공격적 문구 완화"(C6) 미반영 | Opus 4.5 이전 모델을 전제한 처방 | H(사용자 CLAUDE.md 직결) | rule-over-enforcement, fable-5 | 1 / 7 | M | Community | — | Opus 4.5 이전 모델 가정 | 부분개정 | 신모델에서 대문자 절대 규칙의 부작용이 공식화됐다 |
| loop-engineering | 6447 | 07-07 | 출처 다수 full. Cherny 원출처는 미확인(정직 표기) | 담론 | M | 07-08 /goal | 2 / 5 | M | Official + blog | CC /goal·/loop | — | 유지 | /goal 네이티브화 1줄 링크 정도 |
| multi-agent-what-works | 5054 | 08-25 | 벤더 자기보고. 인과 서술 정정은 우수 | Cognition 단일 사례 | H | generator-evaluator, orchestrator | 1 / **0** | H | Industry case | Devin | SWE-1.5, Claude/GPT | 통합 | 멀티에이전트 결정 canonical로 합친다 |
| orchestrator-worker-effort-scaling | 5913 | 11-18(원문은 2025-06 글로 기억, 확인 필요) | 90% 단축 조건 미확인. Opus 4/Sonnet 4 시대 수치 | 리서치 기능 결과를 코딩 일반으로 옮기지 말라는 경고는 있음 | M | multi-agent-what-works, subagents | 1 / 1 | M | Official eng | — | Opus 4/Sonnet 4 | 통합 | 멀티에이전트 클러스터. "노력 규칙을 프롬프트에" 처방은 C9(모델에 보여준 예산 제거 시 비용 감소)와 함께 읽어야 한다 |
| progressive-disclosure | 5014 | 05-26 | "PD는 Skill 전용 공식 패턴"이라고 하지만 rules(path-scoped)·Tool Search·Skills API·Antigravity에 같은 원리가 공식 적용됨. 본 스킬 구조 설명에서 06·07 디렉터리 누락. 1024자 vs 1,536자(C3). 5,000토큰 재첨부(C2) 미연결 | — | H | skills(3단계 표 중복), antigravity-skills | 2 / 14 (SKILL 1) | M | Official | — | — | 부분개정 | 스킬 전용 프레임을 도구·규칙·메모리 공통 원리로 넓힌다 |
| research-methodology | 5010 | 05-26 | "Anthropic docs는 Next.js라 WebFetch는 본문이 텅 빈다": 이후 라운드와 이번 감사에서 code.claude.com·platform 본문을 WebFetch로 받음(C11). Plugin Marketplace를 "2026-05-22"로 단정(trends는 확인 필요로 표기). docs.claude.com 구 도메인. stale "(예정)" 링크 2개, 깨진 `...` 링크. probe-first·확인범위 등급·채널 분리·배치 검증·"증거 미발견 ≠ 부재" 등 4~6차 doctrine 미반영 | — | H | silent-source-substitution, vendor-narrative-provenance, benchmark-score-credulity | 1 / 2 | M | Internal | WebSearch/WebFetch/web-browse | — | 전면개정 | 이 스킬의 연구 절차 정본인데 6차 라운드 교훈이 본문에 없다 |
| skill-description-tuning | 4041 | 05-26 | pushy 출처 오귀속(실제는 Anthropic skill-creator 공식, C4). CC 리스팅 1,536자, `when_to_use`·`paths` 필드(C3), 공식 description 최적화 루프(C5), Opus 4.5+ overtrigger 경고(C6), v2.1.215 자동 발동 후퇴 모두 미반영. 깨진 링크 2개 | 사용자 caveman 사례 하나를 일반 규칙으로 | H | skills, skills-in-practice, description-bloat | 3 / 12 | M | Internal + Official 일부 | CC | Opus 4.5 이전 전제 | 전면개정 | 트리거 정책 정본인데 출처·한도·측정법이 모두 바뀌었다 |
| skills-in-practice-anthropic | 3326 | 07-07 | verbatim 2건은 요약기 경유 | — | H | skill-description-tuning | 1 / 4 | H | Official blog | — | — | 유지 | 저위험. "pushy 관행과 정합" 문장만 C4·C6 기준으로 정정 |
| tool-definition-cost-and-on-demand-loading | 6124 | 11-18 | 벤더 자사 측정. 원문 수치 인용 | — | H | mcp, PD | 2 / **0** | H | Official eng(수집본) | API Tool Search | Opus 4/4.5 수치 | 유지 | 고립 파일. PD와 mcp에서 링크 |
| two-instance-skill-authoring | 3766 | 06-05 | 원문 직접 fetch 안 함(정직 표기) | — | M | generator-evaluator, skill-creator 공식 eval | 2 / 2 | M | Official doc(deep-research 경유) | — | — | 부분개정 | 공식 trigger eval(C5)과 `claude plugin eval`(11 §2)을 정량 경로로 추가하고 원문 대조 |

판정 집계(표에서 추출): 유지 8 · 부분개정 15 · 전면개정 6(memory, skills, subagents, context-reset, research-methodology, skill-description-tuning) · 통합 5(mcp-spec, mcp, subagent-context-inheritance[canonical], multi-agent-what-works, orchestrator) · 역사보존 2 · 신규로대체 1 · 외부검증필요 3(12-standard, antigravity-architecture, antigravity-rules-and-hooks). 합계 40.

## Claim 표 (이번 감사에서 외부·내부 대조한 load-bearing claim)
| ID | 주장 | 근거유형 | 출처 제목+URL | 발표일 | 확인일 | 적용 모델·버전 | 적용 런타임·버전 | 확인범위 | 신뢰도 | 한계 | 적용할 reference/결정 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Sonnet 4.5는 context anxiety 때문에 compaction만으로 부족했다. Opus 4.5에서 reset을, Opus 4.6에서 sprint를 뺐다. planner·evaluator는 유지했고 평가는 끝에서 1회로 옮겼다. evaluator는 "현재 모델이 혼자 안정적으로 못 하는 작업"일 때 비용 값을 한다 | Official Eng Research | Harness design for long-running application development — https://www.anthropic.com/engineering/harness-design-long-running-apps | 2026-03-24 | 2026-12-27 | Sonnet 4.5, Opus 4.5, Opus 4.6 | 사용자 하네스(Agent SDK 실험) | docs-page(WebFetch 요약기가 낸 인용) | M-H | 요약기 경유 인용. 원문 대조 1회 더 권장. 단일 앱 빌드 실험 | context-reset, generator-evaluator, 2026-trends |
| C2 | CC auto-compaction은 각 스킬의 최근 호출을 앞 5,000토큰만 재첨부한다. 합계 25,000토큰이고 최근 호출 순으로 채운다 | Official Doc | Claude Code Skills — https://code.claude.com/docs/en/skills | 미상 | 2026-12-27 | 무관 | CC 현행 | docs-page(요약기 verbatim) | H | 11-18 기록과 일치 | skills, progressive-disclosure |
| C3 | CC 스킬 리스팅에서 description+when_to_use는 합쳐 1,536자에서 잘린다. CC frontmatter는 20종(when_to_use, paths, effort, model, hooks, background 등)이다. CC 밖(Agent Skills 스펙)은 6필드만 허용하고 나머지는 hard error. CC는 미인식 필드를 무시한다 | Official Doc | 동일 | 미상 | 2026-12-27 | 무관 | CC 현행 | docs-page(페이지 109,715자 중 100,000자까지, "Skill descriptions are cut short" 절은 미수신) | H | 마지막 9.7k자 미열람 | skills, skill-description-tuning, progressive-disclosure, rules |
| C4 | Anthropic 공식 skill-creator가 "currently Claude has a tendency to 'undertrigger' skills … make the skill descriptions a little bit 'pushy'"라고 명시한다. 스킬 3개 파일의 "사용자 운영 관행" 표기는 오귀속 | Official Doc(Anthropic 저작 OSS 플러그인) | claude-plugins-official/plugins/skill-creator/skills/skill-creator/SKILL.md L67(로컬 마켓플레이스 사본) | 디렉터리 최종 커밋 2026-12-18 | 2026-12-27 | "currently"(모델 미지정) | CC plugin | full(로컬 파일) | H | 어느 모델 기준인지 원문이 밝히지 않음 | skill-description-tuning, skills, 2026-trends |
| C5 | 공식 description 최적화 루프: should/should-not 쿼리 20개, train 60 / held-out 40 분할, 쿼리당 3회 실행으로 trigger rate 측정, `run_loop.py` | Official Doc / OSS impl | 동일 SKILL.md "Description Optimization" 절 L333–394 | 동일 | 2026-12-27 | 무관 | `claude -p` 필요 | full(로컬) | H | 효과 수치는 미제시 | skill-description-tuning, two-instance |
| C6 | Opus 4.5·4.6은 system prompt에 더 민감하다. undertrigger를 막으려 쓴 프롬프트가 overtrigger를 낳을 수 있으니 "CRITICAL: You MUST…" 같은 문구를 누그러뜨려라. "If in doubt, use [tool]"은 overtrigger를 부른다 | Official Doc | Prompting best practices — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | 미상(현행) | 2026-12-27 | Opus 4.5/4.6(문서는 "모델 이름이 붙은 기법은 그 모델에서 측정됐다"고 명시) | API·전 런타임 | full(원문 마크다운 수신) | H | Fable 5.x/Opus 5.x에 그대로 적용된다는 근거는 아님 | skill-description-tuning, iron-laws, skills |
| C7 | context awareness(남은 토큰 예산 추적)가 있는 모델은 Sonnet 4.5와 Haiku 4.5뿐이다. 창을 비울 때 compaction 대신 새 창에서 시작해 파일시스템으로 상태를 재발견하는 쪽을 고려하라 | Official Doc | 동일 L925, L955 | 동일 | 2026-12-27 | Sonnet 4.5, Haiku 4.5 / "latest models" | 전 런타임 | full | H | "latest models" 범위 미정의 | context-reset, memory |
| C8 | Opus 4.6은 서브에이전트를 과하게 쓰는 경향이 강하다. Opus 5도 이전 모델보다 쉽게 위임한다 | Official Doc | 동일 L1071 | 동일 | 2026-12-27 | Opus 4.6, Opus 5 | 전 런타임 | full | H | — | subagents, multi-agent 클러스터 |
| C9 | Fable 5.2: 상시 위임 지시는 재검토 대상이다. 메모리·노트·지시 파일에 쌓인 주의 문구가 불필요한 승인 요청을 낳는다. "never"는 절대 규칙으로 읽힌다. 모델에게 보여준 토큰 예산을 없애자 성능은 같고 비용이 줄었다. 이전 턴을 편집하는 하네스는 preserved thinking을 무효화하므로 compaction·context editing 외에는 append-only를 유지하라 | Official Doc | Prompting Claude Fable 5.2 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 | 미상(현행) | 2026-12-27 | Fable 5.2 / Mythos 5.2 | API(Messages, preserved thinking) | full(원문 수신) | H | 벤더 내부 테스트. 수치는 자사 측정 | memory, iron-laws, subagents, compaction-impl, orchestrator, claude-md |
| C10 | 현행 공식 lineup은 Fable 5.2/5.1/5, Sonnet 5.6/5.5/5, Opus 5.6/5.5/5/4.8, Haiku 5.5다. 스킬 references는 Fable 5·Opus 5·Sonnet 5에서 멈춰 있다 | Official Doc | Prompting best practices 모델 표 | 동일 | 2026-12-27 | — | — | full | H | 출시일은 미확인 | 01 전반, fable-5, harness-cost |
| C11 | 40개 파일 모두 INDEX에서 링크된다. inbound 0은 4개, 깨진 wikilink는 iron-laws 2·skill-description-tuning 2·research-methodology 1. code.claude.com과 platform.claude.com 본문은 이번에 WebFetch로 받아졌다 | Internal | grep(INDEX.md, references/) · 이번 세션 WebFetch | — | 2026-12-27 | — | — | full | H | 문자열 매칭 기준 | Discoverability 열, research-methodology |
| C12 | 12-standard-components는 "Design Primitives 11개"라고 쓰면서 12항목을 나열한다 | Internal | 파일 본문 L24–36 | — | 2026-12-27 | — | — | full | H | 원 리포 현행 구조는 미확인 | 12-standard-components |

## 하네스 설계 시사점(기존 원칙과 충돌하는 것 별도 표시)
- **[충돌] 트리거 정책**: 스킬은 "pushy + 키워드 나열"을 원칙으로 한다. 공식 출처 두 곳이 갈린다(C4 skill-creator는 pushy, C6 prompting 문서는 신모델 overtrigger 경고). 개정안은 단정 대신 "측정으로 정한다"다. C5 루프로 should/should-not trigger rate를 재고, 오발동이 보이면 완화한다.
- **[충돌] 강제형 규칙(Iron Law·대문자·never)**: C6·C9는 신모델에서 절대 문구가 과잉 준수와 승인 정체를 낳는다고 공식화했다. 사용자 CLAUDE.md의 "Never without an explicit request" 류는 범위와 이유를 붙인 형태로 쓰라는 C9 권고에 이미 상당 부분 맞는다. iron-laws 문서는 이 차이를 다뤄야 한다.
- **[충돌] context reset 근거**: Sonnet 4.5의 context anxiety는 현행 모델의 근거가 아니다(C7). 대신 "새 창 + 파일시스템 상태 재발견"이 공식 대안이고, 기존 handoff 패턴은 이것으로 재정당화할 수 있다. 3/3 vs 0/3 손실 프로파일(harness-cost)이 모델 무관 근거로 남는다.
- **[충돌] generator-evaluator 상시화**: 원문 조건(C1)과 서브에이전트 비용(harness-cost §5, C8·C9 과위임)을 합치면 기본값은 "필요할 때만 독립 검증, 끝에서 1회"다. "작성과 리뷰를 항상 다른 에이전트로"(2026-trends 액션 표)와 충돌한다.
- **[신규] 이전 턴 편집 금지**: preserved thinking 모델에서는 history elide·reminder 수정이 비용과 오류를 낳는다(C9). compaction-impl의 SWE-agent식 elide 권고에 경고가 필요하다.
- **[신규] 메모리는 비용원이기도 하다**: 메모리와 노트가 쌓인 주의 문구의 원천이라는 공식 경고(C9)는 memory 컴포넌트 문서가 다루지 않던 축이다. config-gc나 정기 정리 규칙과 연결된다.
- **[신규] 측정 도구 1급화**: `/skill-doctor`, `claude plugin eval`, skill-creator trigger eval. 감에 의존하는 description 튜닝을 측정 기반으로 바꿀 입력이다.

## (1) 서로 상충하는 권장사항
| # | A쪽 | B쪽 | 성격 |
|---|---|---|---|
| K1 | skill-description-tuning·skills·2026-trends: under-trigger라서 pushy | C6 공식: Opus 4.5+는 overtrigger하니 공격적 문구 완화 / fable-5·skills-in-practice: 과잉 명세 위험 / 07-08 v2.1.215 자동 발동 후퇴 | 공식끼리 상충 + 모델 세대 |
| K2 | iron-laws: "NO X WITHOUT Y" 강제 | fable-5, skills-in-practice(anti-railroading), C9("never" 절대화, 누적 주의 정리) | 모델 세대 |
| K3 | subagents 본문: 독립 컨텍스트, parent 히스토리 안 봄 | subagent-context-inheritance(non-fork도 CLAUDE.md·git status 상속, fork는 전체 상속) / antigravity-subagents: "CC 기본 fork = 전체 상속" | 사실 충돌(3자) |
| K4 | context-reset·memory: Sonnet 4.5 reset 필수 | 2026-06 함의: 1M이면 anxiety 구세대 / 07-08 §6: 1M을 200K로 묶는 스위치 / C7: 새 창 권고 | 근거 축 혼재 |
| K5 | generator-evaluator: 모델 무관 유효 / 2026-trends: 항상 분리 | C1 조건부 / harness-cost: 서브에이전트 세금 / multi-agent-what-works: 핵심은 컨텍스트 비공유 | 과일반화 |
| K6 | hooks: judge hook은 공식 분류 아님 | hook-handler-types: prompt/agent 핸들러 공식 | 사실 반전 |
| K7 | skills: API는 베타 헤더 3종 필요 | skills-api-hosted: GA, 베타 헤더 불요 | 사실 갱신 |
| K8 | skills·PD·skill-description-tuning: description 1024자 hard limit | C3: CC 리스팅 1,536자 절단(1024는 API/spec 경로) | 런타임 구분 누락 |
| K9 | 2026-11 L317·2026-06: 중첩 5단계 | subagent-context-inheritance·07-08: 기본 depth 3 | 정정 미전파 |
| K10 | harness-cost §7: 하네스가 토큰을 최대 40배 벌린다 | CHANGELOG 08-26 정정: 턴 캡 없는 특정 쌍, n=50 | 정정 미전파 |
| K11 | research-methodology: Anthropic docs는 WebFetch로 빈 본문, 막히면 사용자에게 복붙 요청 | 이후 라운드 실측(WebFetch 성공), silent-source-substitution의 probe-first(차단 기록 후 합법 대체 명시) | 절차 갱신 |
| K12 | progressive-disclosure: PD는 Skill 전용 | rules("PD의 rule 버전"), tool-definition-cost("PD 원리를 도구에"), skills-api-hosted | 프레임 좁음 |
| K13 | orchestrator-worker: 노력 규칙을 프롬프트에 박아라 | harness-structure-vs-prose(산문은 전이되지 않음) / C9(보여준 예산 제거 시 비용 감소) | 처방 충돌 |
| K14 | compaction-impl: SWE-agent elide를 이식 후보로 | C9: 이전 턴 편집은 preserved thinking 무효화, append-only | 모델 세대 |
| K15 | claude-md: 캐시로 매 턴 비용 거의 0 | subagent-context-inheritance: 서브에이전트마다 전 계층 복제 | 비용 모델 |
| K16 | memory: 반복 피드백을 메모리에 쌓아라 | C9: 쌓인 주의 문구가 불필요한 승인을 낳으니 정리하라 | 축 누락 |

## (2) 최신 모델에서 불필요해졌을 수 있는 규칙
| 규칙(위치) | 근거 | 권고 |
|---|---|---|
| pushy description, "다음 표현 있으면 자동 발동" 나열(skill-description-tuning, skills, 2026-trends) | C6 overtrigger 경고. 반대 근거 C4는 아직 공식 문구 | 폐기가 아니라 측정 조건부(C5). 오발동이 보이면 완화 |
| Sonnet 4.5 context anxiety 기반 reset 권고(context-reset 결정 표, memory, 2026-trends ⑤) | C1(Opus 4.5에서 제거), C7(awareness는 Sonnet 4.5·Haiku 4.5만) | 역사 절로 내리고, "새 창 + 상태 재발견"과 손실 프로파일로 다시 정당화 |
| sprint별 evaluator 상시 루프(generator-evaluator, 2026-trends 액션 표) | C1(Opus 4.6에서 sprint 제거, 평가는 끝 1회) | 조건부 + 끝 1회를 기본값으로 |
| Iron Law 대문자·절대 문구, Red Flags 표(iron-laws) | C6, C9 | 범위와 이유를 붙인 규칙으로. 결정론이 필요하면 hook으로 |
| Todo/Plan 툴을 컴포넌트로 상정(claude-code-7-components ⑦) | 07-08 v2.1.233 기본 제거 | 목록에서 내리고 복구 스위치로 각주 |
| "서브에이전트로 탐색을 격리하라" 상시 권고(subagents, 2026-trends) | C8, C9, harness-cost §5 | 위임 조건(병렬성·격리 필요·비용) 명시. 상시 위임 문구 제거 |
| 노력 규칙·토큰 예산을 프롬프트로 노출(orchestrator) | C9 | 노출된 예산을 빼는 A/B 후보로 표기 |
| 이전 턴을 elide·편집하는 압축(compaction-impl 이식 후보) | C9 | preserved thinking 모델에선 금지 표기 |

## (3) 중복 클러스터와 canonical 후보
| 클러스터 | 구성 | canonical 후보 | 처리 |
|---|---|---|---|
| A. CC 업데이트 | 2026-06, 2026-07-08, 2026-11 다이제스트 | 신규 "current-runtime-facts"(현행 사실표 1장, 버전·확인일 열 포함) | 다이제스트 3개는 역사보존. 현행 값은 사실표로만 인용 |
| B. 스킬 | skills, progressive-disclosure, skill-description-tuning, skills-in-practice, skills-api-hosted, two-instance, 2026-11 §1, antigravity-skills | skills(메커니즘·필드·한도·수명주기) + skill-description-tuning(트리거·측정) | 3단계 표는 skills 한 곳에만. PD는 cross-cutting 원리 문서로 승격 |
| C. 서브에이전트·멀티에이전트 | subagents, subagent-context-inheritance, multi-agent-what-works, orchestrator-worker, generator-evaluator, harness-cost §5, two-instance | subagent-context-inheritance(메커니즘) + 신규 "multi-agent-decision"(언제 쓰나: 비용·조건·검증 독립성) | subagents 본문은 개념 3문단으로 줄이고 inheritance로 위임 |
| D. 컨텍스트 수명주기 | context-reset, compaction-impl, preselection, harness-cost §1–4, memory §Reset, tool-definition-cost | context-reset-vs-compaction을 "context-lifecycle"로 다시 씀(사전선택→적재→정리→압축→리셋) | 구현 2개(compaction-impl, preselection)는 사례 문서로 유지 |
| E. MCP | mcp, mcp-spec-2026-07-28, tool-definition-cost | mcp | spec은 개정 이력 절로 흡수 |
| F. 개념 | harness-concept, 12-standard, claude-code-7-components, prompt-vs-context, 2026-trends | harness-concept | 12-standard·7-components는 진단 체크리스트 하나로 합침. trends는 연도별 신규 문서 |
| G. Hooks | hooks, hook-handler-types | hooks | 핸들러 표를 원문 대조 뒤 흡수 |
| H. Antigravity | architecture, rules-and-hooks, skills-migration, subagents-mcp-permissions | 현 구조 유지(표면별 분리 합리적) | CC 대조표는 CC canonical 파일을 참조만 하도록 바꿔 사실 이중화를 막는다 |

## (4) 6개 핵심 파일 개정 포인트 상세

### skill-description-tuning (전면개정)
1. 출처 정정: "pushy·under-trigger"는 Anthropic skill-creator 공식 문구다(C4). "사용자 운영 관행"이 아니다. SKIP 키워드와 한국어·영어 병기는 계속 사용자 관행으로 둔다.
2. 상충 병기: C6(Opus 4.5+ overtrigger, 공격적 문구 완화), v2.1.215(/verify·/code-review 자동 실행 중단), fable-5 과잉 명세. 결론은 "기본은 명확하게. pushy 정도는 측정으로 정한다".
3. 한도 정정: CC 리스팅은 description+when_to_use 합계 1,536자에서 잘리므로 핵심 용례를 앞에 둔다(C3). 1024자는 API·claude.ai·Agent Skills 스펙 경로 한도다. 이식성이 목표면 1024를 지킨다.
4. 신규 필드: `when_to_use`(트리거 문구 분리), `paths`(파일 경로 트리거), `disable-model-invocation`·`user-invocable`(11 §1).
5. 측정법 교체: "로그 관찰 + skills-estimate"에 공식 trigger eval(C5: 20쿼리, 60/40, 3회)과 `/skill-doctor`(비용·빈도)를 추가한다. caveman 사례는 사례로 강등.
6. 깨진 링크 2개 수정. 고립 파일 skills-api-hosted의 "1단계에서 걸러지면 본문 안 읽힘" 연결도 추가.

### context-reset-vs-compaction (전면개정)
1. 핵심 한 줄을 Sonnet 4.5 증상에서 "무엇을 어디서 잃는가"로 바꾸고, 오타 "hash에"를 고친다.
2. 모델 축 정리: context anxiety는 Sonnet 4.5 고유 관찰로 역사 절에 둔다. awareness는 Sonnet 4.5·Haiku 4.5만(C7). Opus 4.5에서 reset, 4.6에서 sprint 제거(C1).
3. 현행 근거로 재정당화: compaction 손실 프로파일 3/3 vs 0/3(harness-cost), 공식 "새 창 + 파일시스템 상태 재발견"(C7), 스킬 재첨부 5,000/25,000(C2), 서브에이전트 경계 = compaction 경계(inheritance).
4. 런타임 구분: CC auto-compaction, `/clear`·`/rewind`(/clear 이전 복귀 가능), 1M→200K 스위치(07-08 §6), API `compact_20260112`·`clear_tool_uses`·`clear_thinking`, preserved thinking의 append-only 제약(C9).
5. 결정 표를 모델명 행에서 상황 행으로 바꾼다(세부 식별자를 보존해야 하나, 다음 세션·사람에게 인계하나, 같은 세션을 이어가나).

### generator-evaluator-separation (부분개정)
1. "모델 무관 유효"를 원문 조건으로 교체: 현재 모델이 혼자 안정적으로 못 하는 작업일 때만 비용 값을 한다. 평가는 끝에서 1회(C1).
2. 분리의 실질은 컨텍스트 비공유다(multi-agent-what-works). 라벨만 있는 자기확인은 무효다(fake-multi-agent-verification). 독립 실행 확인 방법을 1절로 추가.
3. 비용 측: 서브에이전트 세금(harness-cost §5), Opus 4.6/5·Fable 5.2 과위임(C8·C9). 권한 평면 적용(Codex auto_review, stress-test 트리) 링크.
4. "commitment bias"는 사용자 측 추론이라는 표기를 유지한다. 07-llm-theory의 self-preference 근거가 있으면 연결한다. Stripe 절은 결정에 무관하니 각주로 내린다.

### subagents (전면개정)
1. 본문 "독립 컨텍스트, parent 히스토리 안 봄"을 삭제하고 inheritance의 확정 표를 요약 인용한다. 개념 + 언제 쓰나만 남긴다.
2. 신모델 위임 거동 추가: Opus 4.6 과사용, Opus 5 쉽게 위임(C8). Fable 5.2는 하네스가 위임을 권하면 쉽게 위임하므로 상시 위임 지시를 재검토하고, 도구 설명에 비용을 적으라(C9).
3. 위임 조건 명시: 병렬성, 격리 필요, 비용(2.6–5.9배, Haiku 고정 −37%). fork와 non-fork 선택 기준.
4. agent-teams 13개 명령은 사용자 셋업 각주로 내린다. cross-session messaging(동료-동료 축)과 named resume을 추가한다.
5. 같은 사실이 antigravity-subagents의 CC 대조표에서 틀려 있으니 함께 고친다.

### research-methodology (전면개정)
1. 도구 한계표를 실측으로 갱신한다. code.claude.com·platform.claude.com은 WebFetch로 받아진다(C11). 다만 요약기 경유 인용과 원문을 구분해야 한다.
2. 4~6차 라운드 doctrine을 본문화한다: probe-first(차단은 "URL·사유" 기록 → 합법 대체 → 대체 사실 명시), 확인범위 등급(full/abstract/snippet/docs-page), 채널 분리 수집, 독립 배치 검증, "증거 미발견 ≠ 부재", 벤더 서사와 메커니즘 분리, 벤치마크 과신 금지, 정정 전파 체크(K9·K10 같은 미전파 방지).
3. 사실 정정: Plugin Marketplace 날짜 단정 제거, 구 도메인 docs.claude.com 교체, "(예정)" 링크 2개와 깨진 `...` 링크 수정.
4. stale 표시 규칙(`status: stale`, `superseded_by`)은 실제로 쓰인 적이 없다. 이번 라운드에서 실제 적용하거나, 경고 블록 방식(08-26 실제 관행)으로 바꾼다.

### progressive-disclosure (부분개정)
1. "Skill 전용 공식 패턴"을 "컨텍스트 적재 공통 원리"로 넓힌다. 스킬 3단계, path-scoped rules, Tool Search `defer_loading`, 코드 실행형 MCP, Skills API, Antigravity, 메모리 인덱스 + 본문 구조까지 포함.
2. 수명주기를 추가한다. Level 2는 호출 후 대화에 남고, 다시 읽히지 않으며, compaction 뒤 앞 5,000토큰만 재첨부된다(C2). 따라서 SKILL.md 앞부분에 라우팅과 핵심 규칙을 둔다.
3. 한도 정정(1,536 vs 1024, C3). 본 스킬 구조 설명에 06·07 디렉터리 추가.
4. 3단계 표는 skills와 중복이므로 한 곳만 남긴다.

## 미확인·차단 목록
- 차단: 없음. WebFetch 3건과 추가 1건이 모두 응답했다.
- 부분 수신: https://code.claude.com/docs/en/skills 는 109,715자 중 100,000자까지만 받았다. "Skill descriptions are cut short" 절과 pushy·trigger 관련 서술 유무는 미확인.
- 요약기 경유: C1·C2·C3은 WebFetch 요약 모델이 낸 인용이라 원문 verbatim 대조를 한 번 더 해야 한다. C6–C10은 원문 마크다운을 받았다.
- 미확인 1: awesome-harness-engineering 리포의 현행 Design Primitives 개수(C12 모순 해소용).
- 미확인 2: Antigravity 2026-10-19 workflows 종료의 실제 시행과 new workflows 명세. agy 현행 버전.
- 미확인 3: CC 현행 hook 이벤트 총수. CC permissions의 deny/ask/allow 평가 순서 원문(antigravity 대조표 정정 근거).
- 미확인 4: orchestrator-worker 원문 게재일(2025-06으로 기억, 확인 필요).
- 미확인 5: skill-creator SKILL.md의 pushy 문구가 언제부터 있었는지, 어느 모델 기준인지. 디렉터리 최종 커밋 2026-12-18만 확인했다.
- 미확인 6: Fable 5.2·Opus 5.6 등 C10 모델들의 출시일.
- 범위 밖: 04–07, 99-sources는 감사하지 않았다(R1a 범위 아님). 다만 harness-cost §7의 정정 미전파 판단에는 CHANGELOG 08-26 기록을 근거로 썼다.
