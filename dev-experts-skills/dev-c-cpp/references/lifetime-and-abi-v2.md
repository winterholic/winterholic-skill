# C/C++의 객체 수명과 경계
2026-12-31 · 전문 판단
cppreference [C++ Lifetime](https://en.cppreference.com/cpp/language/lifetime), [C Lifetime](https://en.cppreference.com/c/language/lifetime) 발췌 확인. 언어 표준·컴파일러별 차이 확인.
## 소유권
C++ 값/RAII·unique_ptr은 기본 선택, shared_ptr은 공유 수명이 실제로 필요한 경우, weak_ptr은 cycle 및 관찰. raw pointer/reference/span은 non-owning 접근에 적합하지만 참조 대상 수명이 더 길어야 한다. vector 재할당·iterator invalidation, string_view/span은 소유하지 않음. C는 명시적 생성/해제 함수와 실패 cleanup 경로.
## 경계
입력의 실제 길이/유효 범위, 단위 및 정수 연산의 overflow 가능성 검증. 크기 계산의 상한, 실패 시 부분 결과 처리와 테스트. 외부 ABI는 alignment/padding/endianness·compiler/runtime·allocator ownership을 계약화. C++ 예외를 C ABI 넘어 전달하지 않는다.
## 성능
복사 회피가 항상 이득은 아니다. cache locality, allocation, branch, vectorization, 데이터 크기·워크로드 측정. 디버그/최적화 빌드 차이. UB가 없다는 증명은 단순 실행 성공으로 대체 불가.
## 검증
정상/경계 입력, 컴파일 경고, 적절한 sanitizer와 fuzz/property test는 자체 격리 fixture에 적용. ASan/UBSan/TSan은 범위가 다르고 완전 증명 아님. 실제 C/C++ compiler/sanitizer/ABI 미실행.

## v3 판단 보강 — 소유하지 않는 관찰자의 수명
[vector::reserve](https://en.cppreference.com/cpp/container/vector/reserve), [weak_ptr](https://en.cppreference.com/cpp/memory/weak_ptr) 표준 라이브러리 해설. 소유자와 관찰자는 다른 역할이다. string_view/span은 복사해도 대상의 수명을 연장하지 않는다. 비동기 queue에 view를 저장하려면 backing owner와 작업 완료 시점의 계약이 필요하며 불명확하면 소유 값을 넘긴다. vector의 capacity를 넘겨 reserve하면 기존 관찰자를 재사용하지 말고 인덱스 등의 안정된 의미로 다시 접근한다(인덱스 역시 삽입·삭제 계약에 의존). 매 삽입마다 reserve하는 것은 불필요한 재할당을 만들 수 있다. weak_ptr은 lock의 결과를 변수로 보관하여 접근 기간의 임시 소유권을 확보한다. expired 사전 검사만으로 접근을 보장하지 않는다. shared_ptr 제어 블록과 대상 객체의 동시 접근 안전성은 별개다.
실행 근거: v3 pilots/w5-language-contracts/ownership.cpp, GCC 14.2 C++20 warnings-as-errors ASan/UBSan 통과. 안전한 수명·재접근·view/snapshot만 확인했고 플랫폼별 ABI·전체 메모리 안전은 보증하지 않는다.
