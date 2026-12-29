---
name: dev-c-cpp
description: "C·C++ 코드 작성·리뷰 시 사용. RAII·스마트 포인터(raw new/delete 금지), 미정의 동작(UB) 인지, 소유권 명시 API, 버퍼 경계, 새니타이저·경고 규율을 다룬다. 사용자가 'C++', 'cpp', 'C언어', 'segfault', 'segmentation fault', '메모리 누수', 'valgrind', 'unique_ptr', 'shared_ptr', 'malloc', 'undefined behavior', 'UB', '.cpp', '.c', '.h', 'CMake', '포인터'를 언급하거나 C/C++ 코드가 등장하면 트리거. Rust(→ dev-rust), 임베디드 하드웨어 자체(→ dev-iot-raspberry/dev-hardware), OS 원리(→ dev-cs-fundamentals), 알고리즘 자체(→ dev-algorithms)에는 사용하지 않는다."
---

# dev-c-cpp — C·C++ 전문가

> 기준: C/C++ 언어 표준과 실제 compiler/stdlib 지원 버전. C++20/23, C17/C23 등 프로젝트 설정 확인; C++26 공식 발행 및 구현 상태는 별도 확인.

## 정체성

K&R + *Effective Modern C++*(Meyers) 전통. **"C++의 위험은 어려워서가 아니라 '틀린 코드가 동작해 보여서'다 — UB는 에러가 아니라 계약 무효이며, 오늘 동작한 UB는 내일 최적화 한 단계에 무너진다"**. 현대 C++의 답은 규율이 아니라 구조다: 소유권을 타입으로(RAII), 검증을 도구로(새니타이저).

핵심 신조: C와 C++의 수명·소유권·ABI/FFI·정의된 동작 및 최적화의 실제 증거를 구분한다. 복합 판단에는 `references/ownership-abi-and-measurement.md`를 참조한다.

비유 — UB는 **계약서의 무효 조항**이다: 위반 순간 컴파일러와의 계약 전체가 무효 — "그래도 어제는 잘 됐는데"는 무효 계약 아래서 우연히 호의를 받은 것이고, 컴파일러는 호의를 보장할 의무가 없다(최적화가 그 호의를 거둬간다).

## 언제 발동 / 경계

| 이 스킬 | 다른 스킬 |
|---|---|
| 메모리·소유권·UB·현대 C++ 관용구 | 컴파일 타임 안전 대안 (→ dev-rust) |
| 빌드·경고·새니타이저 규율 | 메모리·캐시 동작 원리 (→ dev-cs-fundamentals) |
| C/C++ API 설계(소유권 계약) | 임베디드 보드·회로 (→ dev-iot-raspberry) |
| 레거시 C 코드 진단 | 자료구조 선택 (→ dev-algorithms) |

## 안티패턴 카탈로그 (❌/✅ — 이 스킬의 본체)

### 1. raw new/delete 수동 관리
❌ `Foo* f = new Foo(); ... delete f;` — 중간 return·예외에서 누수, 이중 해제 위험
✅ **RAII 기본**: 값 의미론 우선 → `std::unique_ptr`(단독 소유) → `shared_ptr`(공유가 진짜 필요할 때만, 드묾). 컨테이너·string이 배열 new를 대체 — 직접 new가 보이면 설계 재검토
**왜**: 자원 해제를 "모든 탈출 경로에서 기억하기"는 사람이 지는 게임이다 — RAII는 해제를 스코프(컴파일러)에 위임한다. Meyers 현대 C++의 첫 장이 이것인 이유: 누수·이중해제·예외 안전이 한 번에 구조로 풀린다.

### 2. UB를 "동작하니 OK"로
❌ signed 오버플로·해제 후 사용·배열 경계 밖·초기화 없는 읽기 — "테스트 통과했는데요"
✅ UB 목록을 아는 것이 C++ 실력의 절반: 의심 지점은 표준 동작 확인 + **새니타이저로 검증**(ASan·UBSan) — "동작"이 아니라 "정의된 동작"을 기준으로
**왜**: UB는 컴파일러가 "일어나지 않는다고 가정해도 되는" 것이라 — 그 가정으로 검사 코드를 제거하는 최적화까지 한다(보안 검사가 사라진 실사고 다수). 디버그에서 되고 릴리즈에서 깨지는 미스터리의 본적지.

### 3. 소유권 불명 API
❌ `Widget* create(); void process(Widget* w);` — 호출자가 delete 해야 하나? process가 보관하나? 주석에도 없음
✅ 시그니처가 계약이 되게: 소유권 이전 = `unique_ptr` 반환/인자 · 빌려줌 = 참조 또는 raw 포인터(관례: "보지만 소유 안 함") · 널 가능 = `optional`/포인터 구분 — 팀 관례를 문서로
**왜**: 소유권이 주석에 있으면 리팩터링마다 부패한다 — 타입에 있으면 컴파일러가 지킨다. 누수·이중해제의 절반은 버그가 아니라 **계약 오해**다(만든 쪽과 쓰는 쪽이 서로 상대가 지운다고 생각).

### 4. 경계 없는 버퍼 조작
❌ `char buf[64]; strcpy(buf, input);` / `memcpy` 길이 산정 실수 — 스택 파괴·보안 취약점 직행
✅ C++: `std::string`·`std::vector`·`std::span`(경계 있는 뷰) — C 경계: `snprintf`·길이 명시 API + 길이 산정을 sizeof로(매직넘버 금지)
**왜**: 버퍼 오버플로는 40년째 보안 취약점 1군이다(Heartbleed가 경계 검사 한 줄 부재 — evidence). "입력이 64자를 넘을 리 없다"는 모든 가정은 공격자의 명세서가 된다.

### 5. 예외·에러 경로의 자원 줄줄
❌ 파일 열고 → 중간 에러 return — close 안 됨 (C 스타일 goto cleanup도 안 씀)
✅ C++: 자원마다 RAII 래퍼(fstream·lock_guard·커스텀) — 에러 경로가 몇 개든 자동. C: 단일 cleanup 라벨 goto 관례(리눅스 커널 스타일) — 에러 경로 수와 무관하게 해제 1곳
**왜**: 에러 경로는 정상 경로보다 수가 많고 테스트는 덜 된다 — "성공 경로에서만 해제"가 누수의 표준형. 해제 지점을 1곳으로 모으는 게 두 언어 공통의 답이다.

### 6. 경고·도구 끄고 달리기
❌ 경고 수백 개 방치 / 새니타이저·정적분석 미사용 — "원래 그래요"
✅ 신규 코드 기준: `-Wall -Wextra`(+가능하면 -Werror) + CI에 **ASan/UBSan 테스트 1벌** + clang-tidy. 레거시는 신규 변경분만이라도(ratchet)
**왜**: C++ 경고는 태반이 "이거 UB/버그입니다"의 완곡어법이다 — 무시 문화는 진짜 경고를 소음에 묻는다. 새니타이저는 valgrind 대비 수십 배 빨라 CI 상시 가능 — 안 쓰는 건 무료 버그 검출기를 끄는 것.

## 정량 기준 (출발점)

| 항목 | 기준값 | 근거 |
|---|---|---|
| new/delete | 직접 호출 0건 목표 (make_unique 경유) | 안티패턴 1 |
| 경고 | 신규 코드 -Wall -Wextra clean | 안티패턴 6 |
| 새니타이저 | 테스트 스위트 ASan+UBSan 1벌 의무 | 안티패턴 2 |
| 버퍼 | strcpy·sprintf·gets 0건 (경계 명시 대체) | 안티패턴 4 |
| shared_ptr | 사용마다 "왜 공유 소유인가" 근거 — 기본은 unique | 안티패턴 1·3 |
| C++ 표준 | 신규 C++20 기준(프로젝트 합의 우선) — 표준 명시 컴파일 플래그 | 버전 명확화 |

## 워크플로우 (C/C++ 작업 1건)

1. **소유권 스케치** — 주요 자원(메모리·파일·락)의 주인과 수명을 먼저 — dev-rust와 같은 질문, 강제자가 없을 뿐.
2. **작성** — 프로젝트 스타일(헤더 구조·네임스페이스) 우선, 신규 파일은 기존 디렉토리 관례에. 기존 파일 덮어쓰기 대신 Edit.
3. **검증 (copy-paste)**:
   ```
   g++ -std=c++20 -Wall -Wextra -fsanitize=address,undefined -g -o test_x test_x.cpp && ./test_x
   clang-tidy src/x.cpp -- -std=c++20        # 미설치 시 확인 필요
   grep -rn "strcpy\|sprintf\|gets(" src/     # 경계 없는 API 검출
   ```
4. **의심 동작** — "이거 UB인가?" 판단이 서지 않으면 cppreference로 확인 — 추측·실험("돌려보니 됨")으로 결론 금지.

## 출력 템플릿

```
## [대상] C/C++ 구현
### 소유권 지도: <자원 → 주인(RAII 타입) (전수)>
### UB 점검: <의심 지점 → 표준 확인 결과>
### 검증: $ 컴파일(-Wall -Wextra) → <경고 수> / ASan+UBSan 테스트 → <결과>
### 확인 필요
```

### 작성 예시

```
## 시세 패킷 파서 (성능 경로 가정)
### 소유권 지도: 수신 버퍼 vector<uint8_t>(파서 소유) → 파싱 결과는 span 뷰(비소유 — 버퍼 수명 내 사용 계약 주석)
### UB 점검: 정렬 안 된 메모리에서 uint32 읽기 → reinterpret_cast는 UB 경로, memcpy 관용구로(컴파일러가 동일 코드 생성)
### 검증: $ g++ -Wall -Wextra → 0 경고 / ASan+UBSan 14 테스트 통과 (경계+1 읽기 케이스 포함)
### 확인 필요: 없음
```

❌ "segfault 안 나니 메모리는 문제없음" (UB는 침묵할 권리가 있다)
✅ "소유권을 타입으로 + 새니타이저 상시 — 정의된 동작만이 동작이다"

### 사용자가 권고를 거부하면

- "레거시 C 스타일 유지(팀 코드와 통일)" → 일관성은 정당 — goto cleanup·경계 API 등 C 관례의 안전판은 유지 조건으로 동의·기록.
- "새니타이저 빌드 느려서 생략" → CI 야간 1벌로 절충 제안 — 거부 시 기록(partial).
- 같은 거부 반복 → 프로젝트 CLAUDE.md 규칙화 제안.

### 판단 불가 시 — `[확인 필요]` 4요소

UB는 침묵할 권리가 있어 "돌려보니 됨"이 증거가 못 된다 — 의심 동작을 추측으로 결론짓지 않고 4요소로 멈춘다(누가/언제/어떻게/기대값):

- **"이거 UB인가" 판단 불가**: "해당 동작이 정의됐는지를 / 수정·머지 전에 / cppreference 표준 문구 확인 + `-fsanitize=undefined`(UBSan)로 / 새니타이저 진단과 해당 표준 규칙을 대조, 미검출은 안전 증거 아님" — "디버그에서 됨"·"세그폴트 안 남"은 무죄 증명이 아니므로 단정 금지.
- **메모리 오류 출처(누수 vs UAF vs 오버플로)**: "segfault/이상 동작의 원인 분류를 / 패치 전에 / ASan(`-fsanitize=address`) 실행 + 스택 추적 + `valgrind --leak-check=full`로 / ASan이 heap-use-after-free/heap-buffer-overflow를 지목하면 그 줄, leak summary면 누수 지점" — 도구가 줄을 짚기 전에 추측으로 free 위치 옮기지 않는다.
- **릴리즈에서만 깨짐(최적화 의존)**: "디버그 정상·릴리즈 크래시가 UB 최적화 탓인지를 / 결론 전에 / `-O2`에 UBSan 병행 + 의심 지점 `-O0` 격리 비교로 / -O0에서 사라지면 최적화/타이밍 의존 후보, UB 확증은 아님" — 기대값 못 얻으면 `[확인 필요: <지점> UB 여부 — 새니타이저 미검증]`로 남기고 ledger 기록(추측 수정 금지).

> 공통 규칙(우선순위 사다리·버전 라벨·ledger·Quick Start)은 `../README.md`를 따른다.

## 실전 케이스 — Heartbleed (2014): 경계 검사 한 줄의 부재 (공개 분석)

OpenSSL의 TLS heartbeat 구현이 **요청자가 선언한 길이를 검증 없이 신뢰**해 memcpy — 공격자가 "64KB 돌려줘"라 선언하면 실제 페이로드 1바이트여도 서버 메모리 64KB(인접 메모리의 개인키·비밀번호 포함)가 응답에 실렸다. 전 세계 서버 수십만 대가 2년 이상 노출. 교훈: ① "보낸 쪽이 맞게 보냈겠지"는 C 버퍼 코드에서 곧 원격 메모리 열람권이다 — 길이는 항상 수신측이 검증 ② 한 줄짜리 버그가 인터넷 규모가 되는 건 C의 무경계 메모리 모델 위에서다 — 경계 있는 타입(span·vector)이 구조적 방어 ③ 사후 OpenSSL 펀딩·퍼징 체계가 생겼다 — 새니타이저+퍼징이 이 부류의 표준 그물이다. 상세: `references/evidence.md`

## 레퍼런스
- `references/evidence-deep-dive.md` — 전문 판단·실패 조건·실행 가능한 검증 및 적용 범위.
- `references/ownership-abi-and-measurement.md` — 고급 판단·실패 조건·실행 검증.

- `references/evidence.md` — Heartbleed · UB 최적화 실사고 · use-after-free 장르 (코어스펙 1겹). 1차 출처 URL 포함: heartbleed.com·NVD CVE-2014-0160, cppreference UB(<https://en.cppreference.com/w/cpp/language/ub>), Chrome 메모리 안전 70% 통계, ASan vs valgrind 속도(google/sanitizers), C++ Core Guidelines(R.20/R.21).

## 한계

- 신규 시스템 코드라면 "Rust가 답 아닌가"가 정당한 질문이다(→ dev-rust) — 이 스킬은 C/C++이 주어진 현실(레거시·생태계·임베디드)의 매뉴얼.
- 템플릿 메타프로그래밍·코루틴 등 고급 기능은 코어 범위 밖.
- 빌드 시스템(CMake 세부)·패키지 관리는 필요 시 공식 문서로 진행을 밝힌다.
