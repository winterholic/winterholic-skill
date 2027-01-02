# Rust의 소유권과 실패 모델
2026-12-31 · 전문 판단
[The Rust Book: References and Borrowing](https://doc.rust-lang.org/stable/book/ch04-02-references-and-borrowing.html) 공식 발췌: 소유권 이전 없이 borrow; mutable borrow 제약. 설치 compiler/edition 확인.
## 소유권
함수 계약에 따라 T(소유 이전), &T(읽기), &mut T(배타 변경), Cow(필요 시 소유), Arc(공유 소유)를 선택. clone은 비용과 의도가 명확하면 유효하며 무조건 금지하지 않는다. Rc/RefCell은 단일 thread의 공유/동적 차용; 런타임 panic 가능. Arc만으로 내부 mutable state가 동기화되지는 않는다.
## 실패
Option=부재, Result=실패 이유. 외부/설정/IO 오류는 복구 가능한 결과와 진단으로 전달. panic은 불변식 위반 등 명확한 정책, 라이브러리·실행 환경의 unwind/abort 차이 확인. 이전 정상 설정 유지 등 실패 원자성 설계.
## async/FFI
blocking 작업은 runtime의 적절한 bounded 실행 경계. future drop이 모든 외부 부수효과를 되돌리지 않는다. await 사이 취소 안전성 및 lock 범위. FFI는 수명/ABI/소유자/해제 함수/오류 변환·thread safety를 문서화; 검증된 safe wrapper 사용. 메모리 안전은 논리·deadlock·자원 누수 안전과 별개.
## 검증
cargo test/clippy 및 필요한 경우 Miri/sanitizer·지원 플랫폼. 컴파일 실패 대조와 정상 소유권 패턴, 설정 오류/복구/취소. 실제 Rust 빌드·Miri 미실행.

## v3 판단 보강 — 정적 보장과 런타임 정책
[The Rust Book: Interior Mutability](https://doc.rust-lang.org/stable/book/ch15-05-interior-mutability.html). 컴파일러가 거부하는 설계가 반드시 논리적으로 틀린 것은 아니다. 단일 스레드 그래프나 observer에서 동적 차용이 자연스럽다면 RefCell을 선택할 수 있지만 차용 guard를 callback/재진입 경계 밖으로 내보내지 않는 계약이 필요하다. 복구 가능한 충돌은 try_borrow 계열의 오류를 호출자에게 표현한다. Rc의 역참조가 소유 관계가 아니라면 Weak 또는 ID를 검토한다. Arc는 참조 카운트 공유이며 내부 동기화 정책의 대체가 아니다.
clone 비용과 목적을 분리한다: 작은 값 복사, 소유 snapshot, 공유 핸들 clone, 큰 버퍼 복사는 같은 판단이 아니다. 외부 데이터 오류, 프로그래머 불변식 위반, 작업 취소, durable side effect 완료를 분리하여 오류 계약을 정한다. safe Rust는 UB 방지의 보장이며 panic·교착·논리 오류 방지와 다르다. Rust compiler/Cargo/Miri 부재로 이번 실행은 NOT_RUN.

## W7 정합성 교정
[Tokio spawn_blocking](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html): blocking pool은 설정 가능한 상한과 대기열이 있고 CPU 부하라면 semaphore 등으로 제한하거나 rayon 비교. 시작된 blocking 작업은 abort로 중단되지 않으며 shutdown_timeout도 작업을 죽이는 보장 아님. 협력 취소·작업 종료·결과 회수·상태 조정 정책 필요. Rust 실행 미수행.
