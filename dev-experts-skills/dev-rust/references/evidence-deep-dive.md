# Rust: 공유 소유권과 논리적 안전성

Rust Book shared-state concurrency(S03, 15–26, 213행)는 mutex가 보호하는 데이터 접근과 deadlock의 존재를 설명한다. type system의 memory safety를 업무 정합성·liveness의 증거로 확대하지 않는다.

## 설계 판단
| 조건 | 후보 | 비용·검증 |
|---|---|---|
| 한 owner에서 계산 | owned value / borrow | 수명, 불필요 clone 여부 |
| 여러 reader, 변경 없음 | Arc<T> | refcount와 데이터의 Send/Sync |
| 공유 상태 변경 | Mutex/RwLock, actor | 잠금 범위, contention, 순서, queue |
| 대형 buffer 전달 | ownership move / slice | 실제 복사와 lifetime 계약 |
| await를 넘는 작업 | 짧은 lock scope 또는 async-aware primitive | executor blocking, cancel safety |

Arc 자체는 내부 데이터를 동기화하지 않는다. 예: 재고 확인을 lock 안에서 한 뒤 lock을 풀고 나중에 차감하는 코드는 안전한 Rust에서도 논리적 과예약이 가능하다. 검사와 변경을 함께 보호하거나 authoritative 저장소에서 원자 조건을 사용한다. Mutex guard가 await까지 유지될 필요와 실제 runtime의 Send 요구를 분리한다. panic 후 mutex poisoning 정책, Result에 따른 복구 가능성, 외부 효과의 취소 불가성도 확인한다.
clone을 무조건 금지하지 않는다. 작은 immutable configuration snapshot은 유효한 선택이고, 큰 반복 복사나 lock 유지가 병목이면 실제 profiling으로 비교한다. FFI의 안전 계약·ownership·오류·수명은 별도 검증.

## 재현 과제
compile-pass/fail fixture에서 shared mutable state와 borrow boundary, cancellation 후 drop, 동일 입력의 상태 불변식을 테스트. 안전한 코드라도 두 lock의 순서와 starvation을 검증. 현재 rustc/cargo 없음: Rust 컴파일/실행 NOT_RUN. Go/C++ 결과를 Rust 검증으로 전용하지 않는다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
