---
name: context-preselection-repomap
topic: 사전 선택 — 무엇을 넣을지 고르는 축 (Aider repo-map의 구조 그래프 vs 임베딩 vs 에이전트 탐색)
category: 03-patterns
added: 2026-08-26
source: Aider-AI/aider `aider/repomap.py` 본문 직접 열람(라인 번호 표기) + 공식 문서·저자 이슈 답변
tags: [context, preselection, tree-sitter, pagerank, retrieval, 2026-08]
status: partial   # 소스 코드는 직접 확인. 이슈 3건은 귀속 미확인으로 표기
---

# 컨텍스트 사전 선택 (pre-selection)

## 핵심 한 줄
코퍼스의 컨텍스트 관리 축은 지금까지 전부 **사후 압축**(compaction·condenser·요약)이었다. **애초에 무엇을 넣을지 고르는 축**이 비어 있었고, 그 대표 구현이 Aider의 repo-map이다.

> 왜 이 축이 중요한가 — [[harness-cost-measurement]]의 공식 A/B: **peak 335,279 토큰 중 96.3%가 파일 읽기 결과**였다. **압축은 이미 들어온 것을 줄이는 일이고, 사전 선택은 애초에 안 들어오게 하는 일이다.**
> 사후 압축 구현은 → [[context-compaction-implementations]]

---

## Aider repo-map — 3단계

### ① 추출 (tree-sitter)
언어별 `tags.scm` 쿼리를 돌려 캡처 태그가 `name.definition.*` 이면 **def**, `name.reference.*` 이면 **ref** 로만 분류한다. 나머지는 버린다. 산출 단위는 `Tag(rel_fname, fname, name, kind, line)`. (`repomap.py:279-336`)

- **시그니처를 파싱하지 않는다.** 심볼의 정의·참조만 뽑고, 시그니처는 나중에 **원본 소스 라인을 그대로 발췌**하는 방식으로 나온다
- def 는 잡히는데 ref 가 하나도 안 잡히는 언어(주석에 cpp)는 **pygments 렉서로 `Token.Name` 을 긁어 ref 를 backfill** 한다(`line=-1`). (`:338-363`)

### ② 랭킹 (PageRank + 휴리스틱 + personalization)
`networkx.MultiDiGraph` — **노드 = 파일**, **엣지 = 참조자 → 정의자**, 가중치 = `mul * sqrt(참조 횟수)`. `nx.pagerank(G, weight="weight")`. (`:470, 501-525`)

**엣지 가중치 휴리스틱** (`:487-509`) — 설계의 핵심이 여기 있다:

| 조건 | 배수 |
|---|---|
| 사용자가 방금 언급한 식별자 | **×10** |
| snake/kebab/camelCase 이고 **길이 ≥ 8** (= 고유해 보이는 이름) | **×10** |
| `_` 로 시작 (private) | ×0.1 |
| **5개 파일 초과에서 정의된 흔한 이름** | ×0.1 |
| 참조자가 **이미 채팅에 올라온 파일** | **×50** |
| 참조 횟수 | `sqrt` 로 눌러 고빈도 저가치 심볼의 지배를 막음 |

**personalization 벡터** (`:422-445, 519-522`) — 채팅에 추가된 파일 · 사용자가 언급한 파일명 · **경로 성분/베이스네임이 언급 식별자와 겹치는 파일**에 점수를 얹어 **"지금 대화가 향한 곳"으로 랭크 질량을 끌어온다.** dangling 분포에도 같은 벡터를 쓴다.

**★ 최종 선택 단위는 파일이 아니라 심볼이다** (`:533-558`) — 노드 랭크를 out-edge 가중치 비율로 분배해 **(정의 파일, 식별자) 쌍**으로 재집계한다. 즉 산출물은 파일 목록이 아니라 **"어느 파일의 어느 심볼을 보여줄지"의 순위표**다.

### ③ 예산 맞추기 (이진 탐색)
`--map-tokens` 기본 **1k**. 상위 N개 태그를 렌더 → 토큰 카운트 → 상/하한 조정을 반복하는 **이진 탐색**으로 예산에 맞춘다. 시작점 `middle = min(max_map_tokens // 25, num_tags)`. (`:666-706`)

## ⚠️ 예산은 하드 리밋이 아니다 — 소프트 리밋이 **두 겹**

1. **`map_mul_no_files = 8`** — 채팅에 파일이 하나도 없으면 예산에 8을 곱한다(상한 `max_context_window - 4096`). (`:56, 120-132`)
2. **이진 탐색 수렴 조건이 `pct_err < ok_err(0.15)`** — 즉 **예산을 최대 15% 초과한 트리도 채택하고 즉시 break** 한다.
3. 게다가 **토큰 카운트 자체가 근사다** — 200자 미만이면 정확히 세지만 그 이상은 **전체 줄을 100등분 샘플링해 문자당 비율로 외삽**한다. (`:89-101`) ⇒ **맵 크기는 원리적으로 정확할 수 없다.**

**저자 본인의 답변** (이슈 #752, aider v0.40.6):
> *"The --map-tokens option does not specify a hard limit... it does expand it significantly at times, especially when no files..."*

> ⚠️ **미해결 수치 충돌**: 같은 이슈의 사용자 로그는 `--map-tokens 512`에서 **8,210 토큰(약 16배)**, `2048`에서 **32,791 토큰(약 16배)** 을 보여준다. **8배 상한만으로 설명되지 않는다.** 당시 버전 코드가 달랐거나 샘플링 근사·`/tokens` 계산 차이일 수 있다 — **코퍼스에 "8배"만 적으면 실제 관측과 어긋나므로 이 충돌을 함께 기록한다.**
> UI 표시와 실제값 불일치는 별건(#3796, v0.81.3.dev)으로도 제기됐고 **UI 차원에서 고쳐지지 않았다.**

## 캐싱 — 프롬프트 앞부분을 안정화하는 장치
- **2층**: 파일별 태그는 mtime 키의 diskcache(`.aider.tags.cache.v3`, tree-sitter-language-pack 사용 시 v4), 완성된 맵은 인메모리 `map_cache`. (`:35-43, 233-262, 585-627`)
- **`refresh="auto"` 정책이 영리하다** — *직전 맵 생성이 **1.0초를 넘었을 때만*** 캐시를 재사용한다. **싸게 만들 수 있으면 매번 새로 만든다.** (`:600-621`)
- SQLite 캐시가 깨지면 디렉터리를 지우고 재생성, 그래도 실패하면 인메모리 dict 폴백. (`:177-215`)

## ★ 조용한 실패 경로 3개 (이 문서에서 가장 이식 가치 높은 경고)

1. **지원 언어가 아니면 조용히 빠진다** — `filename_to_lang()`이 None 이면 즉시 return, 파서 로드 실패는 `Skipping file ...` 출력 후 return, **해당 언어 `.scm` 쿼리 파일이 없으면 아무 메시지 없이 return**
2. **PageRank 실패도 조용하다** — `ZeroDivisionError` 시 personalization 없이 재시도하고, 그마저 실패하면 **`return []`(빈 맵)로 끝난다** (코드에 `# Issue #1536` 주석)
3. **`RecursionError` 가 나면 세션 전체에서 맵을 영구 비활성화** — *"Disabling repo map, git repo too large?"* 한 줄 출력 후 `max_map_tokens = 0`. **재시도·부분 복구 없음**

⇒ **컨텍스트가 조용히 비는 실패 모드**다. [[../04-anti-patterns/silent-source-substitution]]·[[../04-anti-patterns/fake-multi-agent-verification]]과 **정확히 같은 계열** — 실행 불가가 시끄러운 실패가 아니라 조용한 축소로 나타난다.

## 그 외 설계상 정직해야 할 점
- **순수 그래프 랭킹이 아니다** — `filter_important_files` 로 뽑은 관례적 중요 파일(README 등)을 **랭킹 앞에 무조건 끼워 넣는다**. (`:656-662`) 하드코딩 화이트리스트가 섞여 있다
- **tree-sitter 버전이 랭킹을 흔든다** — 참조 없는 정의에 `weight=0.1` 자기 루프를 추가하는 우회가 있고, 주석에 *"tree-sitter 0.23.2 에서 ruby 의 `def greet(name)` 이 def 이자 ref 로 안 세진다. 0.24.0 은 된다"* 고 적혀 있다. (`:472-479`)
- **첫 스캔이 느리다** — 캐시 안 된 파일이 100개 넘으면 진행률 표시를 켠다(`:386-391`). 초기 스캔 hang 보고 존재(#1587, #2394)
- **세션 도중 끄는 수단이 없다**(#3187)
- **저자 블로그(2023-10-22)의 tree-sitter 전환 사유에 정량 벤치마크가 없다** — 이유는 ⓐ더 풍부한 맵 ⓑpip 로 자동 설치되는 다언어 지원 ⓒuniversal-ctags 외부 설치 제거. **ctags 대비 성능 비교 수치는 그 글에 없다.**

---

## 세 접근의 트레이드오프 (이 문서의 결론)

| | **구조 그래프**(Aider) | **임베딩 인덱스**(Cursor) | **에이전트 탐색**(Claude Code) |
|---|---|---|---|
| 신호 | 정적 참조 그래프 + 발화 personalization | 의미 유사도 | 매 턴 grep/glob/read |
| 인덱스 유지비 | **mtime 캐시 수준으로 싸다** | 인덱싱·서버 왕복 | **0** |
| 신선도 | mtime 기준 | 인덱스 갱신에 종속 | **100%** |
| 설명가능성 | **높다**(왜 들어왔는지 그래프로 추적) | 낮다 | 중간(툴 호출 로그) |
| 이름이 안 겹치는 관련 코드 | 약함 | **강함** | 중간 |
| 비용이 어디로 가나 | 맵 토큰(예산 제어 가능, 단 소프트) | 인프라·프라이버시 | **컨텍스트로 전가** |

**Cursor 쪽 공식 서술** — 임베딩을 만들되 *파일명이나 소스코드를 저장하지 않고*, 파일 경로는 암호화해 서버로 보내며, 코드는 인덱싱 중 메모리에만 있다가 폐기되고, 청크 복호화는 클라이언트에서 한다(`.cursor/keys` 로 커스텀 키 지정 가능).

**Claude Code 쪽 함의** — 인덱스가 없으니 신선도 100%·인프라 0이지만, **탐색 비용이 곧 컨텍스트 비용으로 전가된다.** 공식 쿡북의 **96.3%가 파일 읽기 결과**라는 실측이 정확히 그 값이다. ⇒ **이 하네스에서 사전 선택의 지렛대는 "무엇을 읽을지 고르는 규칙"** 이고, 그것이 CLAUDE.md 산문이 아니라 **툴·서브에이전트 경계 같은 구조**에 있어야 한다는 것이 [[../07-llm-theory/harness-structure-vs-prose]]의 논지와 맞물린다.

## 이식할 만한 설계 결정 4개
1. **요약이 아니라 원본 소스 라인의 부분 발췌** — LLM 이 보는 문자열이 항상 실제 코드와 동일하다. 압축의 손실([[context-compaction-implementations]]의 세부 0/3 소실)이 원리적으로 발생하지 않는다
2. **랭킹 신호를 "누가 누구를 참조하는가" + 사용자 발화 personalization 으로 만든다** — 질의마다 재계산이 싸고 **왜 이게 들어왔는지 설명 가능**하다
3. **예산을 하드 상한이 아니라 이진 탐색으로 채우는 목표치로 다룬다** — 단 위의 소프트 리밋 문제를 함께 감수해야 한다
4. **mtime 기반 증분 캐시로 프롬프트 앞부분을 안정화** — [[context-compaction-implementations]]의 SWE-agent `cache_control` 과 같은 목적(캐시 경계 보호)을 다른 방법으로 달성

## 미확인 / 귀속 주의
- 이슈 **#1308** — 코드에 `# Issue #1308` 주석이 있는 것은 사실이나, 실제 이슈 제목이 캐시 손상 서술과 대응하지 않는다. **주석 존재는 사실, 이슈 내용 귀속은 미확인**
- **#321 을 "svelte 에서 트리시터 결과가 나빠 끈다"의 근거로 쓰지 말 것** — 실제 제목은 *"--map-tokens 0 when using unsupported language"* 로 언어 특정이 없다
- 언어 커버리지 요청 이슈(#4433 PowerShell, #965 Markdown)는 **제목·URL 만 확인**, 본문 미열람
- 학술 근거(repo-level 코드 컨텍스트 선택 논문)는 이 런에서 확보하지 못했다 — **증거 미발견이지 부재 아님**

## 관련 자료
- [[context-compaction-implementations]] — 사후 압축 축(짝)
- [[harness-cost-measurement]] — 96.3%가 파일 읽기 결과라는 실측
- [[../07-llm-theory/harness-structure-vs-prose]] — 지렛대가 산문이 아니라 구조라는 논지
- [[../04-anti-patterns/silent-source-substitution]] — 조용한 실패 계열
- [[../02-components/subagent-context-inheritance]] — 탐색을 서브에이전트로 밀어낼 때의 상속 비용

## 출처
- `Aider-AI/aider` main, `aider/repomap.py` — **본문 직접 열람**(라인 번호는 2026-08-26 기준)
- https://aider.chat/docs/repomap.html · https://aider.chat/2023/10/22/repomap.html
- github.com/Aider-AI/aider/issues/752 (저자 답변 인용) · #3796 · #3187 · #1587 · #2394 · #4433 · #965 (제목·URL 확인)
- https://cursor.com/docs/context/codebase-indexing (WebFetch, 2026-08-26)
- work-history 2026-08-26.md
