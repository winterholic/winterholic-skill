# 소유권·ABI와 실행 검증
C의 명시적 acquire/release·error cleanup과 C++ RAII를 언어별 구분. unique_ptr은 단일 소유, shared_ptr은 실제 공유 소유가 필요할 때, raw pointer/reference/span은 비소유 view 후보(유효 lifetime/nullability 명시). [C++ Core Guidelines R.1/R.2/R.20/R.21](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines). 소유권 없는 포인터 공개 자체를 금지하지 않는다. copy/move/destructor, exception safety, partial initialization, container reallocation/iterator invalidation. RAII는 일반 resource cleanup을 돕지만 외부 transaction의 논리 복구는 별도.
## 계약
signed overflow, out-of-bounds, dangling reference, data race 등 UB와 implementation-defined/unspecified behavior를 구분. object lifetime/alignment/aliasing와 serialization format, endian/padding·struct layout을 공개 wire format으로 가정 금지. C ABI/FFI에서 allocator/free의 짝, calling convention, version/ownership/error·exception crossing 규약. C++ ABI는 compiler/stdlib/build flag까지 확인.
## 검증
실제 compiler/standard/optimization, warnings·ASan/UBSan 등의 지원 환경, positive/negative 계약 및 release tests. sanitizer 통과가 모든 UB 부재를 증명하지 않는다. microbenchmark에서 optimizer/IO/alloc 및 workload·분포·정답을 확인. 공유 C++ fixture는 exception 경로의 RAII와 비소유 view/소유권 전이만 검증하며 전체 native 안전성/ABI를 검증하지 않는다.
