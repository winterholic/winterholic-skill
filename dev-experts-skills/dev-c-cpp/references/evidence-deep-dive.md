# C/C++: 자원 소유권, view 수명, 이식성과 실측

C++ Core Guidelines(S04, R.20/R.21 목록 및 R.20 reason, 8112–8116,8519–8523행)는 ownership 표현과 필요한 경우에만 shared ownership을 권고한다. raw pointer는 비소유 참조로 쓸 수 있다. C에서의 수동 수명 관리와 C++ RAII를 혼동하지 않는다.

## 설계 판단
단일 owner에서 unique_ptr을 이동시키고 observer에게 비소유 reference/span을 전달하는 경우 owner 생존 및 container invalidation 계약이 필요하다. span의 크기 정보는 lifetime이나 모든 access의 자동 검사를 보장하지 않는다. shared_ptr은 control block으로 수명을 공유하되 pointee의 상태에 대한 동기화는 별도. 관계 순환은 weak_ptr 등의 모델을 검토.
예외가 발생해도 RAII owner가 해제되지만 외부 DB write나 송신이 롤백된다는 뜻은 아니다. C API는 acquire 성공 조건, cleanup 순서, allocator와 release 짝, error return을 문서화. C++ ABI는 컴파일러·stdlib·flags·version을 고정하고 FFI 경계에서 실제 layout/ownership 및 예외 전파 계약을 확인.
최적화별 증상 차이는 UB 후보일 뿐 증명이 아니다. sanitizer가 보고한 오류를 확인하고 표준 규칙·실제 compiler behavior와 대조한다. 최적화가 켜졌을 때만 재현되는 정상적인 타이밍/동시성 문제도 가능하다. sanitizer pass로 모든 UB 부재를 선언하지 않는다.

## 실물
ownership.cpp: C++20에서 예외 경로 destructor 1회 실행, shared owner 종료와 weak observer, vector 값 복사를 실제 GCC14.2/UBSan에서 검증했다. C 전용 API, ABI, 모든 메모리 안전성, release 성능은 미검증.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
