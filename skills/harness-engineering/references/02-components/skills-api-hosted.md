---
name: skills-api-hosted
topic: Skills API — 스킬이 로컬 파일에서 호스팅 API 리소스가 됐다 (2026-08-20 GA)
category: 02-components
added: 2026-08-25
volatility: runtime
source: https://platform.claude.com/docs/en/build-with-claude/skills-guide · .../agent-skills/quickstart · https://claude.com/blog/computer-use-skills-api-files-api (전부 본문 확인, 2026-08-25)
tags: [skills, api, deployment, security, workspace, 2026-08]
status: revised-2026-12-27
revision_note: API 관련 내용은 유지하고, 낡은 synced 스킬 절(CLAUDE_CODE_SYNC_SKILLS=1 -p 전용 다운로드)을 현행 자동 동기화(v2.1.273+) 서술로 다시 썼다. skills.md에서 이 문서로 링크를 연결해 고립을 풀고, 링크를 slug 형식으로 바꾸고, 쓰지 않는 조건 절을 추가했다. 이전 skills.md의 "API는 베타 헤더 3종 필요" 서술은 이 문서의 GA 사실과 상충해 skills.md 쪽을 고쳤다. 2026-12-27 감사 반영: 폐기된 append-only 정책 잔존 문장을 삭제했다(A2#8).
verification_note: 표준 6필드 경계와 unexpected-key 에러 문자열, synced 스킬 절은 2026-12-27 Claude Code skills 문서 원문으로 다시 확인했다. API 문서(skills-guide, quickstart)와 베타 헤더 해제는 이번에 다시 열지 않았다(확인 필요). synced 스킬 절은 현행 문서와 달라 다시 썼다.
---

# Skills API (호스팅 스킬)

## 핵심 한 줄
스킬은 이제 **로컬 `.claude/skills/` 파일**과 **워크스페이스에 업로드된 API 리소스** 두 형태로 존재하며, 후자는 **코드 실행 샌드박스에서 돌고 버전이 매겨지며 — 워크스페이스 전체에 공개된다.**

> [[skills]]를 대체하지 않는다. 로컬 스킬의 동작은 그대로이고, 이 문서는 **새로 생긴 배포 경로**를 기록한다.

## 무엇이 GA 됐나 (2026-08-20)
computer use(멀티 액션 턴, HIPAA BAA 대상) · **browser use 툴**(신규, 페이지 구조 인식) · **Skills API** · Files API(자동 만료, 레이트리밋 5배, 조직당 1TB).

## API 표면 (verbatim 확인)

- **목록**: `GET /v1/skills` (`source=custom|anthropic` 필터)
- **생성**: `POST /v1/skills` — multipart form data. **zip 아카이브** 또는 **경로 포함 개별 파일** 둘 다 가능. 응답에 `id`(`skill_01...`)와 `latest_version_id`
- **조회·삭제**: `GET|DELETE /v1/skills/{skill_id}`
- **버전**: `POST /v1/skills/{skill_id}/versions` · `GET /v1/skills/{skill_id}/versions`
- **멀티턴**: 응답의 `container.id`와 `expires_at`을 다음 요청에 넘겨 **같은 컨테이너를 재사용**한다. 산출 파일은 code execution 결과의 `file_id`로 Files API에서 내려받는다
- **첨부**: Messages API의 **`container.skills`** 배열
  ```json
  "container": { "skills": [{"type": "anthropic", "skill_id": "pptx", "version": "latest"}] },
  "tools": [{"type": "code_execution_20260521", "name": "code_execution"}]
  ```
- **`anthropic-version: 2023-06-01`** 사용. **베타 헤더 `skills-2025-10-02`는 더 이상 필요 없다**(보내도 동작).
- 사전 제공 스킬 4종: `pptx` · `xlsx` · `docx` · `pdf`

## ★ 코드 실행 툴이 **필수**다
> Skills **require the code execution tool** to be enabled.

⇒ 로컬 스킬은 지시문만으로 성립하지만, **API 스킬은 샌드박스 컨테이너가 전제**다. 이건 단순한 배포 방식 차이가 아니라 **실행 모델의 차이**다. 모델도 code execution 호환 목록에 있어야 한다.
블로그 표현: *"They run in Claude's code execution sandbox, so there is nothing for you to host."*

## SKILL.md 규격 (API 업로드 기준)
필수이며 업로드 루트(또는 단일 상위 폴더 최상단)에 있어야 한다. YAML frontmatter 필수.
- `name` — **최대 64자**, 소문자·숫자·하이픈만, XML 태그 금지, 예약어 `anthropic`·`claude` 금지
- `description` — **최대 1024자**, 비어 있을 수 없음, XML 태그 금지
- `display_name`(선택) — 최대 255자, 유일할 필요 없음

## 버전 시맨틱
- 커스텀 스킬 버전 ID는 자동 생성 — `skver_01AbCdEfGhIjKlMnOpQrStUv`. `"latest"` 사용 가능
- **각 버전은 델타가 아니라 완전한 스냅샷이다.** *"files omitted during upload are not carried over"* — 업로드 때 빠뜨린 파일은 승계되지 않는다. **부분 업로드는 조용한 삭제와 같다.**
- 새 버전의 `SKILL.md` `name`은 기존 스킬 이름과 **일치해야** 한다
- Anthropic 제공 스킬은 날짜형 버전(`20251013`)

## 한계
- **총 업로드 30MB 미만(비압축)**
- **요청당 최대 20개 스킬**
- 워크스페이스당 스킬 개수 상한은 문서에 명시 없음

## ⚠️ 보안 — 워크스페이스 전체 공개, 테넌트 격리 아님

> **verbatim**: *"Custom Skills are accessible to your entire workspace, not scoped to an end user, conversation, or session. **Any API key in the same workspace can read, invoke, and delete every custom Skill uploaded there.**"*

- 격리 경계는 **워크스페이스**다. 멀티테넌트 플랫폼은 **테넌트당 워크스페이스를 따로 파야 한다**
- 조직당 워크스페이스 기본 상한 **100개**
- ⇒ 업로드한 스킬에 내부 절차·엔드포인트·계정 규칙이 들어 있으면 **같은 워크스페이스의 모든 키가 읽는다.** 로컬 스킬을 API로 올릴 때 이 차이를 반드시 계산해야 한다.

이것은 4차 라운드에서 발견한 **스킬 공급망 보안** 축(claude.ai 동기화 스킬 하드닝, v2.1.228)과 같은 계열이다 — 스킬이 파일을 벗어나 유통되는 순간 **읽기·실행·삭제 권한이 누구에게 있는가**가 설계 변수가 된다. → [[2026-07-08-claude-code-updates]] §8

## progressive disclosure가 API에서도 동일하다 (공식 명시)
> 1단계 — *"This API returns each Skill's metadata: its name and description. Claude loads this metadata at startup to determine which Skills are available. This is the first level of **progressive disclosure**, where Claude discovers Skills without loading their full instructions yet."*
> 2단계 — 태스크가 매칭되면 *"loads its full instructions: the second level of progressive disclosure."*

⇒ [[progressive-disclosure]]의 3단계 모델이 **호스팅 스킬에도 그대로 적용**된다. 따라서 **description 튜닝의 중요도가 API 스킬에서도 동일**하다 — 1단계에서 걸러지면 본문은 아예 안 읽힌다. → [[skill-description-tuning]]

## ★ 이식성 경계 — 로컬 스킬을 그대로 올릴 수 없다

Skills API · claude.ai 업로드 · `package_skill.py` 경로에서 허용되는 frontmatter는 **Agent Skills 스펙 6필드뿐**: `name` · `description` · `license` · `compatibility` · `metadata` · `allowed-tools`.

**스펙 외 필드가 있으면 무시가 아니라 하드 에러다** — *"Unexpected key(s) in SKILL.md frontmatter … Allowed properties are: allowed-tools, compatibility, description, license, metadata, name"* 로 패키징·업로드가 **실패**한다.

⇒ Claude Code 확장(`context: fork`, `disable-model-invocation`, `argument-hint` 등)을 쓴 로컬 스킬은 **그대로 API로 못 올라간다.** 반대로 **6필드만 쓴 frontmatter는 Claude Code에서도 수정 없이 로드**되므로, 로컬·팀 배포 양쪽을 노린다면 **6필드로 제한하는 것이 이식성 전략**이다.

> 검증자 정정: 이것은 "문서와 검증기의 불일치(버그)"가 아니다. 공식 문서(`code.claude.com/docs/en/skills`의 *"Using skill frontmatter outside Claude Code"* 표)가 **의도된 배포경로별 스펙 경계로 명시**하고 에러 문자열까지 싣고 있다. 이를 버그로 보고한 이슈(#25380)는 경계를 오인한 사례다.

### 같은 스킬이 배포 경로별로 다르게 동작한다 (함정)
[2026-12-27 Claude Code skills 문서 원문으로 갱신] claude.ai 계정에 켠 스킬은 claude.ai 계정으로 로그인한 터미널 세션에서 백그라운드로 내려받아 `~/.claude/skills/synced/`에 둔다(v2.1.273+). `CLAUDE_CODE_SYNC_SKILLS=1`은 이제 동기화를 켜는 스위치가 아니라, 처음 동기화하는 머신에서 짧은 비대화형 실행이 목록을 기다리게 하는 용도다. `syncClaudeAiSkills: false`로 끈다. 동기화는 내려받기만 하므로 로컬에서 고친 내용은 다음 동기화에 덮일 수 있다.
본문 동작은 표면마다 다르다. 터미널과 VS Code에서는 `!` 명령이 일반 권한 검사 아래 돌 수 있지만, `!` 줄, `@` 파일 참조, `${CLAUDE_PROJECT_DIR}`·`${CLAUDE_SESSION_ID}`가 리터럴 텍스트로 전달될 수도 있다. Cowork 데스크톱은 `!` 줄을 플레이스홀더로 바꾼다. 클라우드 세션은 권한 검사 아래 `!`를 실행한다.
이름이 겹치면 내장 명령, 번들 스킬, 로컬 스킬, `.claude/commands/` 쪽이 `/<name>`으로 실행되고, synced 스킬은 전체 이름(예 `/anthropic-skills:pdf`)으로 부른다. 다른 알파벳의 유사 글자는 다른 이름으로 취급하고 `claude.ai sync` 라벨로 구분한다.

⇒ **"스킬을 어디에 두느냐"가 "스킬이 무엇을 할 수 있느냐"를 바꾼다.** → [[silent-source-substitution]]과 같은 계열의 함정(같은 것처럼 보이는데 조용히 다르게 동작).

## 결정 함의 (로컬 vs API)

| | 로컬 `.claude/skills/` | Skills API |
|---|---|---|
| 실행 | 지시문(+ 필요 시 로컬 툴) | **코드 실행 샌드박스 필수** |
| 배포 | 파일·git·plugin marketplace | 워크스페이스 업로드, 버전 관리 |
| 가시성 | 내 머신·내 레포 | **워크스페이스 전 API 키** |
| 버전 | git | `skver_...` 스냅샷 / `latest` |
| 크기 | 사실상 자유 | 30MB·요청당 20개 |

**로컬에 두어야 할 것** — 개인 워크플로, 회사 내부 규칙이 박힌 것, 로컬 파일 시스템·git 조작이 본체인 것.
**API로 올릴 것** — 코드로 산출물을 만드는 스킬(문서·스프레드시트 생성 류), 팀이 공유해야 하고 버전 고정이 필요한 것.
⇒ [[mcp-vs-skill]]의 축이 하나 늘었다: 이제 "MCP냐 Skill이냐"만이 아니라 **"로컬 Skill이냐 호스팅 Skill이냐"** 도 물어야 한다.

## 언제 이 컴포넌트를 쓰지 않는가
- 내부 절차, 엔드포인트, 계정 규칙이 담긴 스킬. 같은 워크스페이스의 모든 API 키가 읽고 실행하고 지울 수 있다.
- 로컬 파일 시스템이나 git 조작이 본체인 스킬. API 스킬은 코드 실행 샌드박스에서 돈다.
- Claude Code 확장 필드(`context`, `disable-model-invocation`, `argument-hint` 등)나 동적 주입에 기대는 스킬. 업로드가 hard error로 실패하거나 본문 기능이 동작하지 않는다.
- 테넌트별 격리가 필요한 멀티테넌트 서비스에서 워크스페이스 하나에 몰아 올리는 경우. 격리 경계는 워크스페이스다.

## 관련 자료
- [[skills]] — Claude Code 스킬 정본(frontmatter 20필드, listing 예산)
- [[capability-matrix]] — 런타임별 스킬 경로·필드 차이
- [[progressive-disclosure]] · [[skill-description-tuning]] — API에서도 동일 적용
- [[mcp-vs-skill]] — 축 추가 후보
- [[2026-07-08-claude-code-updates]] — 스킬 공급망 보안 축

## 출처
- https://platform.claude.com/docs/en/build-with-claude/skills-guide (**본문 확인** — 업로드·버전·스코프·한계 verbatim)
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart (**본문 확인** — container.skills·progressive disclosure verbatim)
- https://claude.com/blog/computer-use-skills-api-files-api (2026-08-20, **본문 확인** — GA 범위)
- 베타 헤더 해제(`skills-2025-10-02` 불요)는 검색 요약 경유 — **확인 필요**
