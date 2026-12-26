---
name: 2026-11-claude-code-updates
topic: 2026-11 Claude Code 갱신 — Week 30~37 다이제스트, 스킬 수명주기(압축 뒤 재첨부 한도), plugin eval·--restricted, MCP Skills 확장
category: 01-fundamentals
added: 2026-11-18
source: https://code.claude.com/docs/en/whats-new · https://code.claude.com/docs/en/skills · https://code.claude.com/docs/en/agent-view · https://modelcontextprotocol.io/community/working-groups/skills-over-mcp (따까리 지식도서관 2026-11-10 수집본 발췌 확인)
tags: [claude-code, whats-new, skills, compaction, plugin-eval, restricted, agent-view, skills-over-mcp, 2026-11]
volatility: runtime
status: historical
revision_note: 2026-12-27 historical 전환. 스킬 수명주기 수치(5,000/25,000)는 현행과 일치해 claude-code 런타임 프로파일로 승격했다. §4의 '백그라운드 체인 5단계 캡' 재기재를 정정하고 /skill-doctor 도입 버전 충돌을 표기했다.
verification_note: whats-new 페이지는 항목 나열 수준이고 Week 31·32 는 수집본에 없다. 날짜는 원문에 없어 적지 않았다(Week 번호만). 버전 번호는 원문에 붙은 것만 옮겼다. 수집본은 표가 소실됐다. 이전 다이제스트는 [[2026-06-claude-code-updates]]·[[2026-07-08-claude-code-updates]].
---

# 2026-11 Claude Code 갱신

> 현재 상태는 [[claude-code]] 또는 [[claude-fable-5-2]] 를 보라. 이 문서는 2026-11-18 시점 기록이다(historical).
>
> **정정(2026-12-27)**: ① §4의 "백그라운드 체인은 5단계 캡"은 현행이 아니다. 서브에이전트 중첩 기본은 메인 대화 아래 3층이다(sub-agents 문서). ② §1 스킬 compaction 재첨부 규칙(스킬당 앞 5,000토큰, 합계 25,000토큰)은 현행 skills 문서와 일치한다. 현행 canonical은 [[claude-code]]. ③ `/skill-doctor` 도입 버전은 docs가 v2.1.252, CHANGELOG의 "Added" 줄이 2.1.261 절이라 두 1차 출처가 충돌한다(확인 필요). ④ 이후 추가된 스킬 listing 예산(컨텍스트 1%, 덜 쓰는 스킬부터 description 탈락, 항목당 1,536자)은 이 문서에 없다.

## 핵심 한 줄
7월 다이제스트 이후(Week 30~37) 하네스 설계에 영향이 큰 변화는 ①**스킬이 compaction 뒤 어떻게 살아남는지의 정량 규칙**, ②**플러그인·스킬을 측정하는 `claude plugin eval`·`/skill-doctor`**, ③평가용 `--restricted`, ④MCP 의 Skills 확장이다.

## 본문

### 1. 스킬 수명주기 (skills 문서, 하네스 설계에 가장 직접적)
- 스킬을 호출하면 렌더된 SKILL.md 가 **하나의 메시지로 대화에 들어가 이후 턴에도 남는다.** Claude Code 는 이후 턴에서 **스킬 파일을 다시 읽지 않는다.** 그래서 작업 내내 적용될 지침은 일회성 단계가 아니라 **상시 지침**으로 써야 한다는 것이 원문 권고다.
- `allowed-tools` 허용은 **그 스킬을 호출한 턴 동안만** 유효하고 다음 사용자 메시지에서 해제된다. 지침은 남지만 권한은 남지 않는다.
- 같은 스킬을 렌더 결과가 동일하게 다시 호출하면 본문을 두 번 넣지 않고 "이미 로드됨" 알림만 붙인다. 인자·동적 명령 출력이 달라졌으면 전체를 다시 붙인다.
- **자동 compaction 이 호출한 스킬을 가져가는 규칙(원문)**: 요약 뒤에 각 스킬의 **가장 최근 호출을 다시 붙이되 스킬당 앞 5,000 토큰만**, 재첨부 스킬 전체 합계 **25,000 토큰**, **가장 최근에 호출한 스킬부터** 채운다. 한 세션에서 스킬을 많이 호출했으면 **오래된 스킬은 통째로 빠질 수 있다.**
- 설계 함의: ①SKILL.md 는 **앞 5,000 토큰 안에 라우팅과 핵심 규칙**이 오게 쓴다(뒤쪽 참고 표·부록은 compaction 뒤에 사라질 수 있다). ②큰 스킬은 본문을 줄이고 references 로 보낸다(스킬 progressive disclosure 와 일치). ③스킬을 여러 개 연쇄 호출하는 긴 세션은 앞쪽 스킬이 compaction 뒤 빠진다고 가정한다. 이 사용자의 글자 수 상위 스킬은 handoff 37,022자, html-report 26,999자, skills-estimate 21,100자 등이다(토큰 환산은 미측정, 한국어는 글자당 토큰이 높을 수 있어 5,000 토큰을 넘을 가능성이 크다. 확인 필요).
- 호출 제어: `disable-model-invocation: true` 는 Claude 가 스스로 부르지 못하게 한다(커밋·배포처럼 부작용이 있는 워크플로용). `user-invocable: false` 는 Claude 만 부를 수 있다. 파일을 고치기 싫으면 settings 의 `skillOverrides` 에 `"user-invocable-only"`. 스킬 내용에서 `${CLAUDE_SKILL_DIR}`·`${CLAUDE_PROJECT_DIR}` 치환을 쓸 수 있고, 그러면 `allowed-tools` 의 Bash 규칙이 스킬이 실제로 내리는 명령과 정확히 맞는다.
- 보안: 프로젝트 스킬의 `allowed-tools` 는 **신뢰하지 않은 폴더의 `-p` 실행에서도 적용**된다. 저장소에 들어 있는 스킬의 `allowed-tools` 는 실행 전에 검토하라는 것이 원문이다.

### 2. 측정 도구가 생겼다
- **`claude plugin eval`**: 플러그인(서브에이전트 포함)을 테스트 케이스 묶음에 돌려 채점하고 **플러그인 없는 기준선과 비교**한다. `claude plugin eval init` 이 케이스와 채점기를 초안으로 만든다(Week 37). subagents 문서도 "한 번씩 확인하는 대신 현실적 프롬프트 전반에서 위임 신뢰도를 재라"고 이것을 가리킨다.
- **`/skill-doctor`**: 스킬이 **컨텍스트에서 차지하는 비용과 사용 빈도**를 보여준다(Week 36). 스킬 description 비대([[../04-anti-patterns/description-bloat]])를 감이 아니라 숫자로 점검할 수 있다. 이 사용자에게는 skills-estimate 같은 수동 점수화의 보완재가 될 수 있다(실제 출력 형식은 미확인).
- `/usage`: 플랜 한도를 **스킬·서브에이전트·플러그인·MCP 서버별**로 분해(Week 21). `/context`(컨텍스트 몫)와 짝이다.
- 하네스 효과 측정의 원칙은 [[../03-patterns/harness-cost-measurement]] 가 맡는다. 이 도구들은 그 입력이다.

### 3. 실행·권한 쪽
- **`--restricted`**: 명령 실행 도구와 사용자·프로젝트 설정 **없이** 세션을 띄운다. 원문 용도는 **공유 머신의 평가용 하네스**(Week 35). agent view 문서에는 뷰에서 보내는 모든 세션에 `--restricted` 를 걸 수 있다는 서술이 있고 v2.1.248 이상이 필요하다고 적혀 있다. `--safe-mode`(Week 24)는 모든 커스터마이징을 끄고, `--restricted` 는 실행 도구까지 뺀다는 점이 다르다.
- **`maxEffortLevel`**: 모든 제공자에서 effort 수준 상한(Week 37). `fallbackModel`: 최대 3개 대체 모델을 순서대로(Week 24). `modelPicker`: `/model` 목록 제어(Week 35). `ANTHROPIC_DEFAULT_MODEL`: 새 세션 기본 모델(Week 34).
- WebFetch 는 5분 안에 못 받은 페이지를 **멈추지 않고 실패**시킨다(Week 37). hook 은 `effort.level`·`$CLAUDE_EFFORT` 로 현재 effort 를 본다(Week 19).
- auto mode: 하드 거부 규칙이 허용 예외와 무관하게 무조건 차단(Week 19), 사용자가 요청하지 않은 파괴적 git 명령 차단(Week 25), 변조·`rm -rf` 미해결 변수에 대한 확인(Week 28).

### 4. 세션·에이전트 관리
- `claude agents`(agent view): 모든 세션을 한 화면에서 — 실행 중·내게 막힘·완료(Week 20). 행에 색 상태어와 분류기가 쓴 제목줄(Week 28). `--worktree` 와 연동, `@` 로 다른 세션을 이름으로 언급(Week 33).
- `/fork`: 대화를 복사해 새 백그라운드 세션으로 보내고 계속 작업(Week 29). `/code-review` 는 백그라운드 서브에이전트로 실행(Week 30). `/goal`: 완료 조건이 충족될 때까지 턴을 넘어 계속(Week 20). `/diff`: 편집을 따라가는 라이브 패널(Week 36).
- 동적 워크플로(Week 22): Claude 가 쓴 스크립트로 서브에이전트 수십~수백 개를 오케스트레이션. 서브에이전트가 서브에이전트를 낳는 중첩은 Week 24([[2026-06-claude-code-updates]] 에 기록). *(2026-12-27 정정: "백그라운드 체인 5단계 캡"은 2026-08-26에 이미 현행 아님으로 정정된 값이다. 현행 중첩 기본은 3층.)*
- 출력 스타일: 내장 **Concise**(결과로 시작하고 서두 생략, Week 34).

### 5. MCP 의 Skills 확장
- MCP 커뮤니티에 **Skills Over MCP 워킹그룹**이 있다. 스킬을 MCP 로 **발견·배포·소비**하는 규약을 정한다. 원문 기준 **SEP-2640 Skills Extension 이 Final**, 공식 확장 식별자는 `io.modelcontextprotocol/skills`, 저장소 `modelcontextprotocol/ext-skills`. 기원은 SEP-2076("Agent Skills as a First-Class MCP Primitive")의 논의다.
- 함의: 스킬을 로컬 파일이 아니라 **서버가 제공**하는 길이 열렸다. [[../05-decision-trees/mcp-vs-skill]] 의 경계(절차는 스킬, 접근은 MCP)가 흐려질 수 있다. 사양 본문은 읽지 않았다(확인 필요, [[mcp-spec-2026-07-28]] 참고).

## 관련 자료
- [[2026-06-claude-code-updates]] · [[2026-07-08-claude-code-updates]] — 이전 갱신
- [[../02-components/skills]] — 스킬 컴포넌트, [[../03-patterns/progressive-disclosure]] — 3단계 로딩
- [[../02-components/hook-handler-types]] — 같은 날 추가한 hook 핸들러 5종
- [[../99-sources/ttakkari-kb-harness-collection-2026-11-18]] — 수집본 위치와 한계

## 출처
- https://code.claude.com/docs/en/whats-new (Week 13~37 항목 나열), https://code.claude.com/docs/en/skills, https://code.claude.com/docs/en/agent-view, https://code.claude.com/docs/en/sub-agents
- https://modelcontextprotocol.io/community/working-groups/skills-over-mcp
- 모두 따까리 지식도서관 수집본(2026-11-10), 확인 2026-11-18
