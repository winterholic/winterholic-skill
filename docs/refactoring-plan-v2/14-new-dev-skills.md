# 신규 DEV 전문가 6개 — 상세 개발 계획

상태: PLAN_DRAFT · 2026-12-29 KST. [총괄](12-new-skills-plan.md) 및 [공통 품질 계약](01-quality-contract.md), [DEV 개편](04-dev-experts.md) 적용. [발견]은 이번 검색에서 공식/제작자 페이지와 주제를 확인한 것; 전문 전체·실행·버전·라이선스 검증은 후속 연구에서 수행. [후보]는 추가 조사할 원전. 플랫폼/런타임 지원 여부는 실제 프로젝트의 버전·기기에서 확인하며 문서에 특정 최신 버전을 추정하여 고정하지 않는다. 테스트는 소유하거나 허가된 격리 fixture로만 수행. 비공개 소스·자격증명·사용자 데이터는 공개 저장소에 넣지 않는다.

## NEW-D01 — dev-apple-native (P0)

### 책임 경계
Apple 네이티브 앱의 설계·구현·디버깅·프로파일링·테스트·배포 준비를 담당. Swift, SwiftUI, UIKit, AppKit, iOS/iPadOS/macOS가 초기 핵심. dev-mobile-flutter/react-native는 크로스플랫폼, dev-electron-desktop은 Electron, dev-concurrency는 일반 동시성, dev-on-device-ai는 모델 런타임, BIZ UI/UX는 시각·경험의 판단 책임. 단순 iOS 디자인 검토는 BIZ; 모델 호출이 느린 문제는 원인에 따라 on-device-ai로 재라우팅. watchOS/tvOS/visionOS는 초기 심층 범위 밖으로 명시.

### 지식 지도
- swift-language-runtime: 값/참조 의미, ARC/순환참조, 프로토콜/제네릭, 에러, actor·Sendable·MainActor·structured concurrency, cancellation, Objective-C/C/C++ interop. 버전별 concurrency 검사·ABI·도구 차이.
- ui-state-layout: SwiftUI identity/diff·state/observation/data flow·navigation·scene·lifecycle, UIKit/AppKit 병행, adaptive layout, safe area/keyboard/scroll, Dynamic Type, VoiceOver, focus, 다중 윈도우·macOS 메뉴/키보드. 디자인을 HIG 기본 스타일로만 획일화하지 않는다.
- app-architecture: 단방향 상태·의존성 주입·feature 모듈, async 데이터·캐시·오프라인·오류, SwiftData/Core Data/파일/Keychain 선택, 마이그레이션, 백그라운드 제약·복원·앱 종료.
- system-integration: 권한/entitlement·sandbox·파일 접근, 네트워크·알림·딥링크, 모델/네이티브 라이브러리 번들 및 OS/아키텍처별 호환. 사용자 권한·플랫폼 정책 준수.
- performance: Instruments·Time Profiler·Allocations·Leaks·에너지/열·앱 시작·UI hitch, MainActor 병목, 메모리 수명·캐시, 측정과 실제 기기 비교. 시뮬레이터 성능을 실기기 결과로 보고 금지.
- quality-distribution: Swift Testing/XCTest/XCUITest 선택, fixture/실기기·OS matrix, crash/symbolication, signing/provisioning, App Store 정책·privacy manifest·빌드 아카이브, 업데이트·롤백/지원 경계. 배포 권한 없는 상태에서 출시 주장 금지.

### 원전·실물
- [발견] Apple [SwiftUI](https://developer.apple.com/documentation/swiftui/), [Building your app’s content with SwiftUI](https://developer.apple.com/documentation/technologyoverviews/building-your-apps-content-with-swiftui): 프레임워크 경계와 다중 플랫폼 예제.
- [후보] Swift Language Guide/Swift Evolution, Apple HIG, Swift Concurrency migration guide, Xcode/Instruments/XCTest/Swift Testing/App Review 공식 자료. Apple Landmarks, Destination Video 및 공개 SwiftUI/UIKit/AppKit sample을 버전별로 빌드하고 코드→화면→상태/성능을 연결해 분석.
- 자체 fixture: 앱 전환/회전/키보드·Dynamic Type·복원·권한 거부, 간헐적 렉 및 retain cycle. 샘플의 성공/실패 코드와 실제 기기 화면·프로파일을 함께 기록.

### 산출물·검증
SKILL.md/INDEX + 플랫폼/버전 매트릭스, decision cards, 실제 buildable samples, 진단 playbook 및 evals.
- AP-01: iOS와 macOS에서 작동하는 오프라인 메모 앱. CRUD·저장·검색·키보드·상태복원·접근성. 최소/최신 지원 OS 및 실제 빌드/실기기 상태를 구분.
- AP-02: 긴 목록의 스크롤 hitch와 비동기 작업 취소/메모리 문제를 포함한 fixture. Instruments 전후, 렌더/기능 정합·메모리·에너지 비교.
- AP-03: 모델/외부 네이티브 라이브러리 번들을 사용하는 앱의 signing/arch/entitlement/기기 호환. 샘플 자격증명만 사용하고 실제 배포는 하지 않는다.
- 게이트: 기존 모바일/언어 전문가 조합 대비 실제 native 구현과 장애 판단의 개선. build/test logs, 스크린샷, device/OS/Xcode, 미실행 표면을 기록. 실기기 미보유 시 해당 품질 미검증.

## NEW-D02 — dev-on-device-ai (P0)

### 책임 경계
제약된 기기/로컬 컴퓨터에서 모델을 변환·배치·추론·최적화·검증하는 엔지니어. dev-llm-engineering은 애플리케이션 RAG/eval/출력 품질, agentic-architecture는 서비스형 에이전트 구조, dev-apple-native/android-native는 앱 수명·UI·배포, dev-hardware는 장비 판단, dev-ml-basics는 일반 ML. 특정 모델/런타임을 정답화하지 않는다. 범용 클라우드 LLM 프롬프트 요청에는 발동하지 않는다.

### 지식 지도
- model-runtime-fit: 모델 구조(LLM/임베딩/비전/오디오), tokenizer/컨텍스트/입출력, CPU/GPU/Neural Engine/NPU 및 지원 op, runtime(예: llama.cpp/GGUF, Core ML, MLX, ONNX Runtime, LiteRT)의 실제 기능/버전/OS·기기 선택. 런타임과 모델 포맷을 구분.
- model-conversion-quantization: dtype·weight/activation/KV 양자화의 차이, calibration·변환·op 호환, 텐서 크기·정렬·품질/메모리/속도 tradeoff, golden output 및 tokenizer/채팅 템플릿 검증. 모델 파일·라이선스·해시와 conversion metadata.
- inference-memory: prefill/decode·TTFT·tokens/s·batch/context/KV cache·prompt cache·streaming·cold/warm load·mmap/메모리 복사·GPU offload·CPU/GPU 경쟁, 임베딩과 생성의 분리/공유 실행. 실제 RAM, peak RSS, VRAM/통합 메모리, OOM·열·배터리.
- lifecycle-scheduling: 모델 로드/해제/재사용·취소·동시 요청·백프레셔·앱 전환/메모리 압박, generation/embedding 스케줄링, 오프라인·낮은 기기 성능 fallback. 모델 실행 위치를 임의 추정하지 않고 측정.
- benchmark-evaluation: 기기/OS/runtime/모델/hash/quant/context/prompt/seed·전력/온도·warmup·repeat 고정, task quality와 변환 수치 오차·검색/생성 품질 분리. p50/p95 TTFT/latency, tokens/s, peak memory, energy/thermal, 실패율. 성능과 품질 Pareto 및 비결정성/측정 한계.
- delivery-integrity: 모델 버전·호환성·번들 크기, 서명/해시/원본·허가된 배포, 업데이트/롤백·부분 다운로드/손상, 개인정보/데이터 저장 정책. 클라우드 fallback은 사용자 동의/정책을 따른다.

### 원전·실물
- [발견] Apple [Core ML](https://developer.apple.com/documentation/coreml), [Core ML 모델 성능 분석](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode?changes=l_9), [Core AI Instruments](https://developer.apple.com/documentation/coreai/analyzing-model-runtime-performance-with-instruments?language=data): 지원 환경과 실제 compute/로드/추론 분해를 확인할 후보. Core AI와 Core ML의 지원 차이를 최신 공식 자료에서 확인.
- [후보] llama.cpp 공식 repo의 GGUF·llama-bench·backend docs, Apple MLX/MLX-LM, ONNX Runtime Mobile, Android LiteRT, 모델 공급자의 model card/라이선스, GPTQ/AWQ 및 양자화 연구·재현/반례. 정확한 runtime version/commit pin.
- 실물: 라이선스 확인된 소형 공개 모델 1~2종과 동일 tokenizer/과제, 다양한 quant/runtime을 실제 측정한 보고서·로그·그래프, 저성능 장치의 실패 조건 및 cold/warm 비교. 다른 모델의 성능을 동일 모델 결과처럼 비교하지 않는다.

### 산출물·검증
결정 트리 + runtime capability matrix + memory/capacity estimator(가정 명시) + benchmark manifest/스크립트 + 실제 검증 로그 + 모델 품질 평가/복구 runbook.
- OD-01: 같은 모델의 FP/양자화 변형 및 가능한 2개 runtime을 동일 기기/과제로 비교. 정확도/응답 품질·TTFT/throughput·메모리·발열/전력, 여러 번 반복. 호환 불가 조건은 제외 사유 표시.
- OD-02: 로컬 생성과 임베딩을 동시에 사용하는 가상 앱. 동시 실행/직렬/분리 정책 비교, 검색·생성 독립 점수, 메모리 압박/취소/재개/앱 백그라운드, CPU/GPU 사용 증거.
- OD-03: 손상된 모의 모델 번들/지원되지 않는 op/저메모리 환경. 검증 실패의 명확한 메시지·안전 fallback·구버전 복원. 실제 서비스/자격증명 사용 금지.
- 게이트: 동일 품질 조건의 latency/memory 개선 또는 동일 예산의 task quality 개선; 수치 변환 정합만으로 실제 과제 품질 통과 금지. 기기 없으면 성능 미검증, 특정 장치 결과를 전체 장치로 일반화 금지.

## NEW-D03 — dev-realtime-graphics (P0)

### 책임 경계
실시간 2D/3D 렌더링의 기술적 구현·성능·디버깅. Three.js/WebGL/WebGPU 및 공통 GPU 원리 중심, React Three Fiber는 연동 지식. biz-3d-designer/character/creative-director는 형태·빛·재질/미적 의도, dev-game-engineering은 게임 상태/물리/입력, dev-react는 웹 앱 상태/UI. 일반 CSS UI, 영상 인코딩은 제외.

### 지식 지도
- rendering-foundations: 좌표계/행렬·카메라·투영·scene graph·rasterization·depth/stencil/blend·shader·texture·sampling, linear/sRGB/HDR·tone mapping, PBR의 기본과 비물리적 stylization 적용 조건.
- lighting-materials: direct/indirect·environment map·shadow·bias·reflection·normal·roughness/metalness·fog/atmosphere·postprocessing, 실제 화면의 품질 문제와 GPU 비용의 관계.
- asset-pipeline: glTF/GLB·좌표/scale·애니메이션/skin·텍스처/압축(KTX 등)·LOD·mesh optimization·로딩/캐싱·material sharing·asset validation. 불일치한 원본 에셋을 무리하게 엔진 코드로 덮지 않는다.
- gpu-performance: CPU vs GPU bound, frame time/p95·draw calls·batch/instance/merge·frustum/occlusion culling·LOD·shadow resolution·render targets·overdraw·memory. 실제 장치의 profiler, 시각 품질과 성능의 Pareto.
- web-integration: WebGL/WebGPU capability·브라우저/모바일 차이, context lost/recreate, dispose·리소스 수명, render on demand vs continuous, canvas resize/device pixel ratio, React lifecycle/상태와 프레임 루프 분리, fallback.
- quality-debug: 렌더 아티팩트, z-fighting·색공간·shadow acne·텍스처 왜곡·프레임 hitch·메모리 누수, reference render 비교, 재현 scene 및 설정 스냅샷. 프레임 수 향상만으로 그림자·정체성 제거 금지.

### 원전·실물
- [발견] Three.js [Optimize Lots of Objects](https://threejs.org/manual/pages/optimize-lots-of-objects.html), [Cleanup](https://threejs.org/manual/pages/cleanup.html), [Making a Game](https://threejs.org/manual/pages/game.html).
- [발견] Khronos [glTF](https://www.khronos.org/gltf/): 포맷/샘플/검증 도구의 조사 출발점.
- [후보] WebGPU/WGSL W3C 규격, Khronos WebGL spec, Real-Time Rendering(Akenine-Möller 등), GPU Gems, Three.js/R3F 공식 예제, Khronos glTF Sample Assets 및 Sample Viewer, 브라우저/장치별 WebGPU 상태. Sample Assets 개별 라이선스 확인.
- 실물: 하나의 3D 장면에서 광원/재질·색공간/인스턴싱/LOD를 한 변수씩 변경한 실제 캡처·프레임 추적·메모리. 고품질 저사양 stylized scene과 고비용 photoreal scene의 의도 차이도 함께 분석.

### 산출물·검증
지식 지도 + shader/asset/scene decision cards + 작은 실행 가능한 scene/성능 fixture + 프로파일/시각 캡처·품질 보고서.
- RG-01: 다수 나무·건물·동물이 있는 stylized 월드. 기존 미적 방향을 보존하며 instance/batch/LOD·조명 최적화. 동일 카메라/해상도 비교·frame time/CPU/GPU/메모리·실제 화면.
- RG-02: 모바일/데스크톱 브라우저·WebGL/WebGPU 지원 차이 및 context loss/재로딩. 지원 불가 시 안전한 fallback, 메모리 누수/resize.
- RG-03: 색공간/조명/그림자/재질 문제가 포함된 fixture를 실제 렌더에서 식별하고 최소 변경. 정상 예시의 의도적 stylization은 유지.
- 게이트: 미적 의도/기능 회귀 없이 target device/scene에서 개선 증거. 시각 캡처와 성능 모두 필요. 도구가 WebGPU를 지원한다는 문서만으로 실기기 통과 금지.

## NEW-D04 — dev-game-engineering (P1)

### 책임 경계
인터랙티브 월드·게임의 동작, 상태, 시뮬레이션, 입력, 물리, 저장과 복구를 설계·구현. biz-game-designer는 플레이 경험/규칙/밸런스, dev-realtime-graphics는 그림/프레임 GPU 비용, biz-motion/3D는 에셋/동작 연출. 게임 루프와 물리의 구현 책임은 이 스킬. 단순 CSS 애니메이션이나 그래픽스 셰이더 구현은 제외.

### 지식 지도
- loop-time-input: fixed vs variable timestep, interpolation, delta/time scaling/pause, input mapping·buffer·keyboard/touch/gamepad, camera control/comfort, browser visibility/focus. 프레임률과 게임 속도를 분리.
- state-architecture: entity/component/ECS vs 객체/scene 구조, 상태기계·event·command·ownership·lifecycle, rules/state transitions, deterministic replay의 적용 범위, 테스트 가능한 경계. 작은 프로젝트에 과도한 ECS/네트워크 시스템 강요 금지.
- motion-physics: collision layers·trigger·kinematic/rigid body·grounding·slope·tunneling·animation state/blend·root motion, 물리 tick과 렌더 보간, NPC 이동/steering/pathfinding·navmesh·행동 상태/막힘 복구.
- world-interaction: 지역/오브젝트 ID·상호작용/피드백·트리거·door/teleport/vehicle·world streaming·asset lifecycle, 저장/복원·schema migration·데이터 유효성·진행 상태.
- platform-network: 엔진 선택(Three.js+physics vs Godot/Unity/Unreal 등), 장치별 입력/성능·오프라인, multiplayer가 필요한 경우 authoritative state·latency/reconciliation 기초만 포함. 온라인 기능/부정 방지 우회 금지.
- debug-quality: replay·step·seed·state snapshot·physics debug·frame/input latency·soak, unreachable state·softlock·중복 상호작용·저장 손상·경계 지형. 테스트 자동화와 실제 플레이 경험 비교.

### 원전·실물
- [발견] Godot [Physics interpolation](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html) 및 [demo](https://store.godotengine.org/asset/godot-foundation/physics-interpolation-demo/), Three.js [Making a Game](https://threejs.org/manual/pages/game.html).
- [후보] Game Programming Patterns(Robert Nystrom), Gaffer on Games의 timestep 자료, Godot/Unity/Unreal·Rapier 공식 문서, 공개 엔진 demo/작은 게임 코드의 저장·입력·물리 사례. 특정 엔진 버전과 샘플 라이선스 기록.
- 실물: 동일 이동 경로의 고정/가변 tick, 보간 on/off, 불안정한 카메라 vs 개선, NPC stuck/recovery, 상태 저장 전후 replay. 실제 플레이 영상·state log·입력 이벤트·기기 측정 함께 보관.

### 산출물·검증
게임 루프/상태 계약, 의사결정 카드, playable reference implementation, 자동 시나리오/리플레이/상태 검증 fixture, 성능/기능 로그.
- GE-01: 작은 탐험 월드에 이동·달리기·차량/썰매·NPC 인사/따라오기·텔레포트 구현. 30/60/변동 프레임·키보드/터치·pause/focus 복귀에서 동일 규칙, 끼임/낙하/반복 입력 검증.
- GE-02: 문·동굴·상호작용 상태, 지역 전환·저장/재접속·구버전 저장 데이터. 유실/중복/softlock 없는지 fixture.
- GE-03: 작은 앱에 적절한 단순 구조 vs 과설계 비교. 입력/물리/렌더 경계의 변경 비용, soak 및 프로파일. 플레이 재미 자체는 game-designer가 별도 평가.
- 게이트: 기존 system-design/react/3D 조합보다 상호작용 상태·타이밍 안정성과 재현성이 향상. 실제 플레이 및 자동 검증 모두 필요.

## NEW-D05 — dev-sdk-design (P1)

### 책임 경계
타 개발자가 소비하는 라이브러리·SDK·프레임워크·플러그인 생태계의 공개 계약과 DX를 설계. dev-rest-api-design은 HTTP 서비스 계약, dev-api-integration은 외부 API 소비, clean-architecture/system-design은 내부 구조, dev-tech-writing은 문서 작성, biz-cto는 기술 전략. 공개 API/ABI/확장 계약·호환/배포·예제의 일관성은 이 스킬이 책임진다. 단일 앱 내부 private 함수나 일반 CRUD에는 과도한 프레임워크화 금지.

### 지식 지도
- public-contracts: 사용자 JTBD·사용 흐름, 최소 API surface, naming/types/errors/defaults·sync/async/cancellation·resource lifetime·thread safety·idempotency, behavioral/source/binary/wire compatibility 구분. 구현을 노출하는 편의 API와 추상화의 비용.
- architecture-extensibility: 모듈/패키지·core/adapters·extension points·plugin discovery/lifecycle·capabilities·dependency injection, stable vs experimental API, 버전 협상 및 graceful degradation. 설계 의도가 검증되지 않은 확장 포인트는 만들지 않음.
- compatibility-evolution: 명시적인 공개 API와 SemVer, deprecation/지원 정책·마이그레이션·schema version, breaking detection·consumer contracts·기존 사용자 데이터. API major version과 패키지 버전 차이.
- developer-experience: 설치/첫 실행·quickstart·예제의 정확성/최소 구성, 오류 진단·문서/타입/자동완성·관측, 테스트 환경 및 실제 신규 개발자의 성공 경로. 내부 테스트 통과와 사용 가능성 구분.
- packaging-distribution: Python/JS/Java/Rust 등 대상 언어의 빌드·패키지·lock·dependencies·platform matrix, provenance/SBOM·license·release artifacts·reproducible build. registry publish는 권한/사용자 승인 필요.
- testing-governance: public contract regression·golden fixture·실제 외부 consumer 프로젝트·migration/upgrade/downgrade·load/concurrency·fault tests, compatibility report 및 release gates. 내부 프로젝트 소스를 SDK fixture로 무단 복제하지 않는다.

### 원전·실물
- [발견] Google [AIP-185 API Versioning](https://google.aip.dev/185), [SemVer specification](https://github.com/semver/semver/blob/master/semver.md): 공개 계약/버전 정책의 서로 다른 맥락 조사.
- [후보] Rust API Guidelines, Swift API Design Guidelines, Microsoft .NET Framework Design Guidelines, Stripe/Google 공개 SDK, Python packaging/ npm/ Maven 공식, OSGi/Gradle 등 plugin API 사례, API compatibility 도구의 제한. source/ABI/wire 조건별 반례.
- 실물: 사용 허가된 공개 SDK의 quickstart/API/error/deprecation/migration 사례, 패키지 1.x→2.x 변경 기록, 외부 consumer 예제와 실제 설치/실행, 내부 구현 누출·과추상화·불명확 오류의 자체 대조 fixture.

### 산출물·검증
API 계약/확장 포인트·지원 정책·ADR/호환성 매트릭스, 최소 SDK+consumer fixture, public API diff·migration 테스트, release checklist, 독립 quickstart 기록.
- SDK-01: 간단한 provider/adapter 프레임워크를 서로 다른 2개 소비자와 구현. core 독립성·오류/취소·타입·확장 가능성·불필요 의존성.
- SDK-02: 기존 1.x 소비자에서 호환 변경/비호환 변경/폐기 API 적용. 설치·계약 테스트·데이터 마이그레이션·지원 버전별 결과, 정확한 version policy.
- SDK-03: 독립 작업자가 문서만으로 처음 사용·plugin 추가·문제 해결. 성공률·실패/설명 누락·시간/재질문 수. 개인 소스 반입 금지; 자체 fixture 사용.
- 게이트: 기존 시스템 설계/REST/기술문서 조합보다 공개 계약 안정성과 소비자 성공 경험 개선, 설치/빌드/실행·호환성 증거 필수. 내부 테스트 숫자만으로 출시 가능 판정 금지.

## NEW-D06 — dev-android-native (P1)

### 책임 경계
Android SDK 기반 네이티브 앱 설계·구현·테스트·배포 준비, Jetpack Compose와 기존 Views의 병행. dev-kotlin은 언어/coroutine 자체(현행 본문에서 Android 플랫폼 미보유를 명시), dev-mobile-react-native/flutter는 크로스플랫폼, dev-on-device-ai는 모델 런타임, dev-apple-native는 다른 플랫폼. Android 단순 Kotlin 문법에는 기존 스킬 활용.

### 지식 지도
- platform-lifecycle: Activity/Service/Broadcast/Process lifecycle, configuration/process death·saved state, app lifecycle/background restrictions, Android SDK/ART/Gradle·AGP·target/min SDK·version matrix. 장치/OS별 정책의 최신 확인.
- compose-ui-state: recomposition/stability·state hoisting·UDF·ViewModel·Flow/collectAsStateWithLifecycle·navigation·layout/window size/insets/keyboard·Compose/View interop, adaptive phones/tablets/foldables, accessibility/TalkBack·text scale.
- app-data: repository·Room/DataStore·오프라인/동기화·권한·storage·network/cache·WorkManager·notifications·deep links·error recovery. 작은 앱에서 불필요한 다계층 구조와 모듈화를 피한다.
- performance: startup·jank·frame metrics·memory·battery·ANR·StrictMode·Perfetto/Profiler·Macrobenchmark/Baseline Profiles, 실제 저사양/고사양 장치·release build 조건을 구별.
- security-distribution: runtime permission·manifest·secure storage·network configuration·signing·R8·APK/AAB·Play 정책/데이터 안전·업데이트/호환. 사용자 권한 및 플랫폼 정책 보존.
- testing-debug: unit/Compose UI/instrumented tests, emulator vs real device, rotation/process death/background·network loss·permissions·API levels·localization·input, crash/ANR root cause 및 로그.

### 원전·실물
- [발견] Android Developers [Guide to app architecture](https://developer.android.com/topic/architecture?authuser=0000), [Now in Android architecture learning journey](https://github.com/android/nowinandroid/blob/main/docs/ArchitectureLearningJourney.md), [Compose Baseline Profiles](https://developer.android.com/develop/ui/compose/performance/baseline-profiles?authuser=302792331).
- [후보] Kotlin/Jetpack Compose/Android lifecycle/WorkManager/Room/Perfetto/Android testing 및 Google Play 공식 문서, Android sample repos(Jetsnack 등)와 release notes; 지원 버전/장치 확인. 원전의 규모를 소규모 앱에 그대로 강요하지 않는다.
- 실물: adaptive list/detail 앱, offline-first 데이터, process death와 상태복구, baseline profile 전후 startup/jank·메모리, 권한 거부 상태. 실제 화면/기기와 실행 로그.

### 산출물·검증
버전/기기 matrix + architecture/lifecycle 지식 허브 + 실행 가능한 Compose/Views samples + 성능/상태/배포 fixture + 정책 갱신 레지스트리.
- AN-01: 오프라인 목록/검색/상세 앱. 회전/창 크기/프로세스 재생성/키보드/오류/접근성·다양한 OS.
- AN-02: startup/스크롤 hitch fixture. release build의 Macrobenchmark/Perfetto·메모리, 동일 기능의 개선 전후 및 실제 장치 결과.
- AN-03: 백그라운드 동기화·권한 거부·네트워크 단절·앱 재시작·버전 업그레이드. 데이터 불변식 및 사용자 메시지·롤백.
- 게이트: 기존 Kotlin/크로스플랫폼 전문가 조합 대비 실제 native 상태/기기 호환·성능·복구 개선. 에뮬레이터만 수행 시 실제 기기/발열/배터리 평가 미검증.
