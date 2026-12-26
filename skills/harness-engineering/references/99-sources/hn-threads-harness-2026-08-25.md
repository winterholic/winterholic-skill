---
name: hn-threads-harness-2026-08-25
topic: 하네스 관련 HN 원 스레드 색인 (ID·점수·댓글수, 직접 열람 여부 표기)
category: 99-sources
added: 2026-08-25
source: hn.algolia.com API + news.ycombinator.com (댓글 트리 파싱)
tags: [primary-source, hacker-news, community, index]
status: active
---

# HN 원 스레드 색인

5차 라운드 R2(HN 전용 런)가 **Algolia API로 댓글 트리를 파싱해 직접 열람**한 스레드 목록. 2차 요약 매체 경유가 아니다.
→ 도달 가능성 자체에 대해서는 [[../04-anti-patterns/silent-source-substitution]] 참조 (**HN은 접근 가능, Reddit은 차단**).

## 직접 열람 (✅)

| ID | 주제 | 점수/댓글 | 회수한 것 |
|---|---|---|---|
| **49051361** | Anthropic "New rules of context engineering for Claude 5" (2026-07-24) | 463 / 404 | 모순 누적론(`anon-3988`), 튜닝 무용론(`firasd`), `simonw`의 "use your own judgement" 일화 → [[../04-anti-patterns/instruction-file-decay]] |
| **49023019** | Dex Horthy, "Why Software Factories Fail (**harness engineering is not enough**)" | 394 / 272 | **저자 본인(`dhorthy`) 참전** + StrongDM dark factory 당사자 2인 + 이해상충 정보 + 세대 상대성 반론 (아래 상술) |
| **46809708** | Vercel "AGENTS.md outperforms skills in our agent evals" | 524 / 196 | **56% 케이스에서 스킬 미호출** + **33케이스 규모 반박** |
| **47034087** | arXiv 2602.11988 "Evaluating AGENTS.md" | 232 / 161 | 하위 폴더별 AGENTS.md 처방(= path-scoped rules 수렴), 룰 튜닝 자기기만 경고 |
| **46098838** | 하네스가 주입하는 것 들여다보기 | 748 / 290 | **`ANTHROPIC_BASE_URL` 로깅 프록시 계측법**, 룰 vs 강제장치 논쟁 |
| **47942492** | "malware reminder가 서브에이전트 거부를 유발" (이슈 #49363) | 252 / 147 | 아래 상술 |
| **47581701** | 출력 토큰 절감 universal CLAUDE.md | 471 / 162 | 벤치가 단발 설명형에 편향·에이전트 루프 미적용 반론, **비용 대부분은 출력이 아니라 입력 토큰** |
| **49376287** | "I am morally opposed to updating my Claude.md" | 29 / 28 | stale rule drag 한 문장 (후반부는 논쟁으로 흐름) |
| **49056022** | 서브에이전트 비용 메커니즘 | 28 / 13 | 서브에이전트 컨텍스트 중복·뉘앙스 소실. **단 원 주장은 반증됨** |

## 49023019 상술 — "하네스만으로는 부족하다"

- **저자 본인의 논지 한정**: 쟁점은 *"모델이 코드를 개선할 수 있나"* 가 아니라 **"완전 무인 방치 시 코드베이스가 슬롭으로 붕괴하는가"** 다. 좋은 리팩터가 나오려면 **사람이 「무엇을 고쳐야 하는지」 알 만큼 코드베이스를 이해**해야 하고, `review this code` 같은 범용 프롬프트는 바닥을 올릴 뿐이다. 대상은 vibe coding이 아니라 **복잡한 프로덕션 코드베이스**라고 스스로 범위를 한정
- **당사자 정정**: `jaytaylor`(StrongDM AI Lab) — `factory.strongdm.ai/weather-report`는 방치가 아니라 **"의미 있는 개선이 있을 때만" 월 1회꼴 갱신**
- **이해상충 재료**: `sythe2o0`(전직 StrongDM) — 회사는 매각됐고 전 CTO가 그 아이디어를 잇는 컨설팅으로 옮겼다. ⇒ **성공 서사의 주요 발신자가 그 서사로 사업을 한다** → [[../04-anti-patterns/vendor-narrative-provenance]]
- **세대 상대성 반론**: `fishtoaster` — 원 실험이 2025-07 lights-off인데 모델이 2025 가을~2026 봄에 도약했으므로 그 이전 경험에 근거한 판단은 현재에 잘 적용되지 않는다. ⇒ **하네스 결론에 「어느 모델 세대의 관찰인가」를 항상 붙여야 한다**

## 47942492 상술 — 컨텍스트 정리가 능력에 영향을 준다

- 매 `Read`마다 붙는 **악성코드 검사 시스템 리마인더**를 에이전트가 *"코드를 수정·작성하면 안 된다"* 로 해석해 **작업을 중단**하고, **실패한 세션도 과금**된다(이슈 #49363)
- 그 리마인더가 백엔드 모델 시스템 프롬프트가 아니라 **벤더 하네스가 요청에 주입하는 것**이라는 이해가 스레드에서 제시된다
- **★ 재현 절차**: 최근 버그가 **"1시간 유휴 후 발동하는 컨텍스트 정리 최적화"** 때문이라, 재현하려면 **한 시간 놀린 뒤 인컨텍스트 검색을 찍어봐야** 한다
- **★★ 핵심 함의**(`Majromax`): **정상 동작하는 컨텍스트 정리조차 모델 능력에 영향을 줄 수 있으므로, 「유휴 후 세션 연속성」은 회귀 테스트 스위트의 측정 대상이어야 한다.** → [[../04-anti-patterns/product-layer-silent-regression]]의 진단 축에 **시간 변수**를 더한다

## 미열람 — 다음 라운드 후보 (검색 메타데이터만)

`47096210` compaction이 디스크에 남은 데이터를 버린다(31/23) · `49289654` How Compaction Works in Pi(211/91) · `47938417` 좋은 AGENTS.md는 모델 업그레이드, 나쁜 건 없느니만 못하다(142/43) · `48441589` Do agents.md files help coding agents?(54/45) · `46723384` CLAUDE.md 스캐폴딩했다고 밴당했다(749/638)

## 인용 시 주의
- 점수·댓글 수는 **화제성이지 검증이 아니다.** 이 색인의 항목 대부분은 `sourceType: community`이며, 재현 절차가 붙은 것(프록시 계측·유휴 1시간 재현)만 실무 근거로 승격된다
- 스레드 안의 수치 주장은 **원 출처를 따로 확인**해야 한다
