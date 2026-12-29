# 소유권과 async 실행 경계
ownership은 값의 수명과 drop 책임, borrowing은 참조의 유효 범위/alias 계약. borrow checker 거부는 현재 표현으로 안전성을 증명하지 못한다는 뜻이지 설계 목적 자체가 틀렸다는 뜻은 아니다. 소유 구조/수명 분리·index/handle·clone·Arc 선택. clone은 값 크기/빈도와 실제 의미에 따라 유효. RefCell은 runtime borrow 검사, Mutex/RwLock은 thread-safe 공유의 후보; lock scope/await/deadlock과 비용. Send/Sync는 타입과 구현 계약이며 모든 논리 race를 방지하지 않는다.
## 오류·실행
Result의 복구/전파·error context와 panic의 프로그램 불변식. unwrap은 테스트/증명된 불변식에서 의미 있는 선택일 수 있으나 외부 입력에 무조건 적용 금지. async future의 poll/실행기·blocking work, task ownership·drop/cancellation safety. 부분 완료된 I/O나 외부 side effect의 재시도 계약. unsafe는 실제 안전성 불변식·최소 범위·검토 필요. [Rust Book](https://doc.rust-lang.org/stable/book/)의 ownership/concurrency 원전 발췌 확인.
## 검증
compile-fail/positive contract, cargo test/clippy 및 적절한 도구, task cancel·lock scope·drop, FFI/ABI와 실제 runtime. compiler 안전성은 업무 정확성/성능 보장 아님. 이 환경에 rustc가 없어 컴파일/실행 NOT_RUN.
