# 동시성의 핵심은 불변식과 수명
2026-12-31 · 전문 판단
Python [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html), Go [context cancellation](https://go.dev/doc/database/cancel-operations), Java [virtual threads](https://dev.java/learn/api/virtual-threads/) 공식 발췌를 비교. 각 런타임의 취소/스케줄/메모리 모델은 다르다.
## 안전과 진행
data race(동기화 없는 충돌 접근)와 논리 race(허용된 interleaving이 업무 규칙 위반)를 구분. visibility/ordering/happens-before와 atomicity는 별개. check-then-act는 단일 atomic/lock/transaction 경계가 필요. 여러 상태의 invariant는 각각 atomic으로 바꾸는 것만으로 보호되지 않는다. lock 순서와 범위, 외부 I/O를 lock 안에 두는 비용. process-local lock은 분산 DB의 무결성 보호 아님.
## 수명과 과부하
task owner, start/join/cancel, deadline 전달, bounded queue·semaphore·admission, overload 정책(거부/대기/버림은 계약에 맞춤). Little의 법칙 L≈λW는 안정적 평균에 한정. 무제한 task/queue는 지연과 메모리를 늘린다. retry는 상한/지연/멱등성과 취소, 부분 성공을 다룬다. thread 취소가 임의 실행을 강제 종료한다는 가정 금지.
## 실제 검증
barrier/event로 순서를 강제한 재현, 정상 및 race variant, cleanup·bounded wait, stress/race detector는 보조. wave8 asyncio 및 thread barrier fixture에서 논리 race와 취소를 재현한다. 여러 언어 메모리 모델/분산 환경의 완전 증명 아님.
