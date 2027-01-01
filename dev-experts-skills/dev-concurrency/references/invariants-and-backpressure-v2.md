# 동시성의 핵심은 불변식과 수명
2026-12-31 · 전문 판단
Python [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html), Go [context cancellation](https://go.dev/doc/database/cancel-operations), Java [virtual threads](https://dev.java/learn/api/virtual-threads/) 공식 발췌를 비교. 각 런타임의 취소/스케줄/메모리 모델은 다르다.
## 안전과 진행
data race(동기화 없는 충돌 접근)와 논리 race(허용된 interleaving이 업무 규칙 위반)를 구분. visibility/ordering/happens-before와 atomicity는 별개. check-then-act는 단일 atomic/lock/transaction 경계가 필요. 여러 상태의 invariant는 각각 atomic으로 바꾸는 것만으로 보호되지 않는다. lock 순서와 범위, 외부 I/O를 lock 안에 두는 비용. process-local lock은 분산 DB의 무결성 보호 아님.
## 수명과 과부하
task owner, start/join/cancel, deadline 전달, bounded queue·semaphore·admission, overload 정책(거부/대기/버림은 계약에 맞춤). Little의 법칙 L≈λW는 안정적 평균에 한정. 무제한 task/queue는 지연과 메모리를 늘린다. retry는 상한/지연/멱등성과 취소, 부분 성공을 다룬다. thread 취소가 임의 실행을 강제 종료한다는 가정 금지.
## 실제 검증
barrier/event로 순서를 강제한 재현, 정상 및 race variant, cleanup·bounded wait, stress/race detector는 보조. wave8 asyncio 및 thread barrier fixture에서 논리 race와 취소를 재현한다. 여러 언어 메모리 모델/분산 환경의 완전 증명 아님.

## v3 판단 보강 — 종료 가능한 부하 제어
Go 공식 [pipelines and cancellation](https://go.dev/blog/pipelines)을 공통 수명 사례로 활용하되 언어별 동기화 보장은 해당 런타임 명세에 위임한다. producer와 consumer의 수명 관계, admission, inflight, queue 및 완료의 의미를 구별한다. 병목의 처리량을 넘는 유입이 지속되면 queue 용량 증대는 지연을 미룰 뿐이다. bounded queue가 가득 찰 때 대기·거절·최신 값 합치기 중 어떤 정책이 적합한지는 손실 허용 여부와 deadline으로 결정한다. 재고 변경·감사 원장처럼 모든 이벤트가 필요한 경우 단순 conflation 금지. UI progress처럼 최신 값만 중요한 경우 conflation은 유효하다.
취소→종료 관찰→외부 결과 확인을 각각 설계한다. 공유 불변식을 지키는 atomic 연산과 락은 논리 race까지 자동 제거하지 않는다. 단일 writer도 프로세스 밖의 writer나 중간 await가 허용하는 interleaving을 별도로 점검한다. race detector와 스트레스 테스트는 반례 탐지 도구이며 증명이 아니다.
실행 근거: Go race fixture의 취소·종료 계약, Kotlin 실제 cancelAndJoin/finally 완료를 확인했다. queue 과부하 실험·각 메모리 모델·서비스 단위 회귀는 미수행.
