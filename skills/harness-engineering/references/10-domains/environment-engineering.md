---
name: environment-engineering
topic: 저장소·지시 파일·린트·CI·브라우저·운영 빌드 검증처럼 에이전트가 일하는 환경을 설계하는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: R3:H1·H2·H3·H4·H5·H6·H7·H8, R5-09·R5-10·R5-12·R5-13·R5-16·R5-17·R5-26·R5-27, R4:C-33, 내부 사례(운영 빌드 검증, 2026-12-12)
tags: [agent-friendly-repo, agents-md, custom-lint, ci, browser-verification, production-build]
status: active
verification_note: OpenAI·Stripe 사실은 V-R3·V-R5 원문 대조(2026-12-27)에서 confirmed. "executable docs"는 원문에 없는 표현이라 쓰지 않았다(원문 표현은 executable plans, doc-gardening). R5-16 의 "하지 마라 30개" 수치는 V-R5 판정상 일화 1건이라 임계값으로 쓰지 않았다.
---

# 환경 엔지니어링

## 핵심 한 줄
에이전트에게 지시를 더 쓰기 전에 에이전트가 보는 환경을 고친다. 저장소를 기록 시스템으로, 지시 파일을 짧은 지도로, 린트·CI 오류를 수정 지시 채널로 만들고, 검증은 실제로 출하되는 형태에서 한다.

## 언제 이 hub 를 여나
- "AGENTS.md 나 CLAUDE.md 를 얼마나 길게 써야 해?"
- "에이전트가 팀 규칙을 자꾸 어겨. 지시를 더 넣어야 해, 다른 방법이 있어?"
- "에이전트가 만든 화면을 어떻게 검증해야 믿을 수 있어?"
- "문서가 금방 낡아. 누가 어떻게 관리하게 해?"
- "에이전트에게 권한 확인 없이 돌려도 되는 조건이 뭐야?"

## 핵심 원칙
1. **저장소가 기록 시스템이다.** OpenAI Codex 팀은 저장소 안의 버전 관리되는 산출물만 에이전트가 볼 수 있다고 보고 Slack·문서·암묵지를 저장소로 옮겼다. 다이어그램 제목은 "What Codex can't see doesn't exist."다 [R3:H2]. 이 팀은 손으로 쓴 코드 없이 약 100만 줄, PR 약 1,500개를 냈다고 보고했다 [R3:H1, 벤더 자사 사례·외부 재현 없음].
2. **지시 파일은 약 100줄짜리 목차다.** 큰 단일 AGENTS.md 는 실패했고 "A short AGENTS.md (roughly 100 lines)"를 지도로 두고 docs/ 아래 설계·실행 계획·명세로 링크했다 [R3:H3]. 100줄은 그 팀의 값이지 규범이 아니다. Augment 는 100–150줄 파일에 참조 문서를 붙이자 지표가 10–15% 올랐고, 참조되지 않은 `_docs/`는 10% 미만만 읽혔다고 보고했다 [R5-16, 벤더 내부 eval]. 지도에서 링크하지 않은 문서는 없는 것과 비슷하다.
3. **커스텀 린트 오류 메시지가 조향 채널이다.** "Because the lints are custom, we write the error messages to inject remediation instructions into agent context." [R3:H4]. 계층 의존 방향, 파일 크기, 명명, 문서 교차링크를 기계로 강제한다. 린터 출력은 어느 런타임의 에이전트든 같이 읽는다. 그래서 런타임 사이에서 이식되는 결정론적 조향 수단이다(R3 시사점, 해석).
4. **정리는 백그라운드로 계속 돈다.** 매주 금요일 20%를 "AI slop" 정리에 썼지만 확장되지 않았다. 그래서 편차를 찾아 리팩터링 PR 을 여는 반복 작업과 저장소에 인코딩한 golden principles 로 바꿨다 [R3:H6]. 낡은 문서를 찾아 고치는 "doc-gardening" 에이전트와 저장소 안 실행 계획(executable plans)도 같은 맥락이다 [R3:H5]. "executable docs"라는 표현은 원문에 없다.
5. **예측 가능한 작은 결정은 코드로, 에이전트는 상자 안에.** Stripe 의 blueprint 는 lint·push 같은 결정론적 노드와 구현·CI 실패 수정 같은 에이전트 노드를 섞은 상태기계다 [R5-10]. 로컬 lint 는 5초 미만이고 CI 는 최대 2회다. 규칙은 거의 전부 하위 디렉터리 조건부다 [R5-09]. 약 500개 도구 중 에이전트별로 작은 부분집합만 준다 [R5-10].
6. **격리가 권한 프롬프트 제거의 전제다.** Stripe devbox 는 프로덕션과 인터넷에서 격리돼 있어 사람의 권한 확인 없이 돈다 [R5-09]. 이 전제 없이 권한 확인만 지우면 사례를 오독한 것이다.
7. **검증은 에이전트가 직접 관찰하게 한다.** Codex 팀은 worktree 마다 앱 인스턴스와 임시 관측 스택(LogQL·PromQL)을 띄우고 Chrome DevTools Protocol 을 연결했다 [R3:H7]. Anthropic 장기 실행 하네스는 Puppeteer MCP 로 e2e 브라우저 검증을 한 뒤에만 기능을 통과로 표시하게 했다 [R5-17].
8. **출하되는 형태에서 검증한다.** 내부 사례에서 디자인 개편을 개발 서버로만 확인하고 배포했다가 운영 화면의 레이아웃이 깨졌다. 운영 빌드는 공유 CSS 묶음을 디자인 시스템 CSS 보다 먼저 링크해서 같은 우선순위 재정의가 운영에서만 졌다. 이후 CSS 링크 순서 검사 스크립트를 넣고, 화면 캡처는 운영 빌드 미리보기에서 넓은 폭까지 찍게 바꿨다 [내부 사례, 2026-12-12]. 개발 서버 통과는 운영 통과의 증거가 아니다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 지시 파일이 길어지고 규칙이 무시됨 | 짧은 목차로 줄이고 세부는 링크된 문서로. 링크 없는 문서는 두지 않음 | [[claude-md]], [[progressive-disclosure]] |
| 같은 규칙 위반이 반복 | 산문 규칙 추가 대신 린트·CI 검사와 수정 지시가 담긴 오류 메시지 | [[enforcement-placement-and-promotion]] |
| 디렉터리마다 규칙이 다름 | 전역 규칙 대신 경로 범위 규칙 | [[rules]] |
| 문서가 금방 낡음 | 문서 최신성 검사와 주기적 정리 작업, 사실당 소유자 하나 | [[living-docs-governance]], [[instruction-file-decay]] |
| UI·웹 결과 검증 | 브라우저 자동화로 직접 관찰. 운영 빌드에서 확인 | [[completion-verification-family]] |
| 권한 확인 없이 돌리고 싶음 | 먼저 프로덕션·인터넷·실데이터 격리를 갖춤 | [[trust-security]] |
| 하네스를 덜어내려 함 | 테스트·문서·린트 상태부터 점검 | [[harness-lightening-and-removal]] |
| 에이전트 대응 저장소 수준 점검 | 축별 체크(빌드, 테스트, 문서, 관측, 보안). Factory 8축은 분류 참고로만 [R5-26] | [[harness-decision-framework]] |

## 적용하지 말아야 할 조건
- OpenAI 의 최소 병합 게이트와 에이전트 간 리뷰를 저처리량 개인 저장소에 옮기지 않는다. 저자 스스로 "would be irresponsible in a low-throughput environment"라고 한정했다 [R3:H8].
- 100줄을 모든 저장소의 규범으로 쓰지 않는다 [R3:H3].
- "하지 마라 30개 이상이면 PR 시간 2배"를 임계값으로 쓰지 않는다. 원문에서 CRUD 과제 1건의 예시다 [R5-16, V-R5 정정].
- "Stripe PR 96%가 에이전트로 만들어진다"를 인용하지 않는다. 영상 설명문에만 있고 분모와 정의를 모른다 [R5-11].
- 테스트와 문서 상태가 좋은 저장소에 지시 파일을 습관적으로 키우지 않는다. 상태가 좋으면 AGENTS.md 가 거의 필요 없다는 반론이 있다 [R5-27, 커뮤니티 의견].
- 개발 서버나 단위 테스트 통과만으로 화면·배포 결과를 "확인했다"고 보고하지 않는다.

## 측정 지표
- PR 당 CI 라운드 수와 로컬 lint 시간
- 지시 파일의 낡은 참조 비율. 한 연구는 저장소 356개 표본의 23.0%에서 stale 참조를 찾았다 [R4:C-33, preprint abstract]
- 지도에서 링크된 문서와 링크 안 된 문서의 실제 열람률
- 같은 규칙 위반의 재발 횟수(린트로 옮긴 전후)
- 운영 형태에서 검증한 비율과 출하 뒤 발견된 결함 수

## 관련 자료
- [[claude-md]] — 지시 파일 컴포넌트와 크기 기준
- [[rules]] — 경로 범위 규칙
- [[progressive-disclosure]] — 지도에서 세부로 내려가는 로딩 구조
- [[living-docs-governance]] — 문서 4역할과 사실당 단일 소유자
- [[instruction-file-decay]] — 지시 파일 부패
- [[skill-vs-hook-vs-claude-md]] — 규칙을 어디에 굳힐지
- [[ttakkari-harness-audit-2026-11]] — 내부 하네스 점검 사례
- [[completion-verification-family]] — 완료·검증 안티패턴 계열
- [[harness-portability]] — 린트 메시지처럼 런타임 사이에서 이식되는 수단

## 출처
- OpenAI "Harness engineering: leveraging Codex in an agent-first world", Ryan Lopopolo, 2026-02-11: https://openai.com/index/harness-engineering/ (R3:H1-H8, R5-12)
- Stripe Minions Part 1 (2026-02-09), Part 2 (2026-02-19): https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents (R5-09·R5-10)
- Augment "How to write good AGENTS.md files" (2026-04-22): https://www.augmentcode.com/blog/how-to-write-good-agents-dot-md-files (R5-16)
- Anthropic "Effective harnesses for long-running agents" (2025-11-26): https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (R5-17)
- Vercel d0 https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools (R5-13), Factory Agent Readiness https://factory.com/product/agent-readiness (R5-26), HN 47938417 (R5-27)
- arXiv preprint 2606.09090 (R4:C-33)
- 내부 사례: 프론트 디자인 개편 운영 빌드 결함(2026-12-12), 사용자 메모리 기록
- 연구·검증 파일: evidence/harness-engineering-20261227/research/R3-openai-cross.md, R5-industry.md, V-R3.md, V-R5.md
