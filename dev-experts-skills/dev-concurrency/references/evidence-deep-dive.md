# 메모리 가시성과 논리적 불변식

Go Memory Model(S04, 2022-06-06, Requirement 2/3)은 happens-before 및 데이터 레이스 없는 실행의 순차 일관성 의미를 정의한다. 해당 언어의 memory model과 synchronization 계약을 따르며 다른 언어에 세부 의미를 그대로 대입하지 않는다.

## 보호 범위
데이터 레이스가 없는 실행에서도 논리적인 경쟁은 가능하다. 예: balance 읽기/검사와 차감이 서로 다른 보호 구역에 있으면 두 worker가 모두 승인을 받을 수 있다. 하나의 atomic 값이나 mutex 사용 자체가 전체 불변식의 증거는 아니다.
공유 core_contracts.py의 Python 실제 thread 테스트는 두 요청의 검사 완료를 Barrier로 정렬한 뒤 차감하도록 한다. 잘못된 구현은 승인 2건·잔액 -1, 검사와 차감을 하나의 lock으로 묶은 구현은 승인 1건·잔액 0. Python GIL 유무와 무관한 논리 순서 문제를 보여주며 다른 언어 memory model을 증명하지 않는다.

## 도구 선택
- 공유 불변식이 작고 짧은 경우: 단일 lock의 단순성과 contention 비교. lock 안에 느린 I/O를 두는 경우 수명/순서/취소 고려.
- owner queue: backpressure와 종료 처리, slow consumer, 순서와 중복 정책.
- atomic/CAS: 대상 범위, 실패 반복 비용, ABA 등의 조건을 언어/자료구조에 맞춰 검토.
- DB/외부 부수효과: local mutex가 여러 프로세스·DB 쓰기·원격 처리의 원자성을 보장하지 않는다. 저장소 transaction/조건부 갱신과 결과 확인.

결정적인 일정 제어 테스트는 실패를 재현하는 수단이지 모든 interleaving을 커버하지 않는다. 실제 stress, race detector, cancellation/timeout, 자원 종료를 별도 검사한다.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.

## 2차 실행 검증 (2026-12-30)
두 스레드가 별도 SQLite 연결을 사용해 동시에 동일 키를 기록했다. 하나 저장, 하나 중복이며 재고 조건부 갱신 한 건만 성공했다. SQLite 쓰기 직렬화에 한정하고 언어 메모리 모델/분산 락으로 일반화하지 않는다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
