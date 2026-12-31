# 06 — 신규 12 후보: 처음부터 전문가 라이브러리로
전부 v2 IMPLEMENTED_UNVALIDATED. 기존 [13~15 상세 설계](../refactoring-plan-v2/12-new-skills-plan.md) 및 [27 신규 workpacks](../refactoring-plan-v2/27-new-skills-workpacks.md)의 요구는 입력으로 보존한다. 후보 SKILL 및 2 reference, pilot brief는 재사용하되 반복되는 공통 검증 문구 대신 각 분야의 깊은 판단 지식을 구축. 실제 설치/자동발견/라우팅 격리 확인 전 기본 활성화 금지. 독립 수락을 통과한 후보만 catalog/설치 계약·인접 스킬 양쪽 경계를 같은 작업 단위에서 갱신.

## BIZ 5
### NEW-B01 biz-creative-director
책임: 관객에게 남길 인상·감정·이해를 형태/빛/색/소리/시간/서사 관계로 통합. 단일 자산 전문 제작, 기능 정책, 게임 규칙 자체와 구분. 연구: art direction, style bible, visual semiotics, 세계관·매체 변주·creative critique, 제한된 예산에서의 품질 보존. 제작자 사례(브랜드/게임/영화/전시)의 실제 산출물을 분석; Pentagram/Blender Studio 등 원문과 실물 구분. 같은 brief에서 다른 표현 문법 3개와 대표 실물, 보존할 기존 강점, 매체간 handoff, near-miss. 독립 비평에서 일관성/변주/인상/기능/비용 분리.
### NEW-B02 biz-game-designer
책임: 규칙을 플레이 경험으로 전환; 엔진 기술·미감·제품 경제성의 역할 분리. 연구: MDA 관련 원전 전문, meaningful choice, core/long loop·reward/economy, 탐험/공간/랜드마크, level design/pacing, onboarding, NPC interaction·동기·접근성·난이도. 후보 실제 사례: Zelda의 발견/환경 단서, Animal Crossing의 생활/관계, Journey의 정서와 이동. 제작자 인터뷰·공개 실물과 실제 플레이 가능한 범위로 비교하고 추측 표시. 실물: 작은 독자 greybox에서 다양한 탐험/상호작용, 실패/복귀/텔레포트·NPC 반응, 선택의 의미. 세션 길이나 보상 횟수만으로 재미를 판단하지 않는다.
### NEW-B03 biz-video-director
책임: 관객과 메시지를 시간축의 샷·시점·조명·편집·음향으로 변환. 연구: cinematography·montage·continuity/의도적 단절, lens/perspective, blocking, pacing, 장르별 서사·정보, 광고·교육·웹툰형 동영상·단편 애니·3D/모션 그래픽. 공개 감독/제작자 breakdown, 실제 광고/영화/애니 장면의 타임코드·소리/컷/구도 분석. 같은 사실/브리프의 15~60초 서로 다른 연출의 animatic+실제 렌더; 프레임/재생/음향/자막/권리 검사. 빠른 편집·과도한 효과를 품질로 간주하지 않는다. 영상 콘텐츠 기획과 인코딩 역할 분리.
### NEW-B04 biz-sound-designer
책임: 소리의 의미·감정·공간·상호작용 및 믹스. 연구: psychoacoustics, masking·loudness·dynamics, ambience/foley·cue/event, interactive audio·transition/loop·variation·청각 피로, voice/music/SFX mix, 플랫폼별 loudness. 실제 허가된 사운드 제작 breakdown 및 직접 청취, EBU/ITU 등 공식 기준. 실물: 독자 stems와 cue sheet, loop/전환, 음량 맞춘 A/B, 모노/이어폰·저음량 재생 및 의미 대안. LUFS 합격=미감 합격 아님. 권리·동의 없는 음성 복제/샘플 재배포 금지.
### NEW-B05 biz-instructional-designer
책임: 역량→교육·실습·평가·피드백; 개인 공부 전략/교과 전문 지식 분리. 연구: backward design, cognitive load, retrieval/spacing, worked example/fading, mastery, UDL, transfer·assessment validity·rubric, tutor feedback. 실제 교육과정/수업·실습/평가 자료 비교. 실물: 작은 독자 SQL/코딩/업무 단원, 선수지식/오답 유형·단계별 도움, 동치 정답 및 지연 전이 과제; 실제 채점/재계산, 교육 효과는 독립 학습자/전문가 평가 없으면 미확정.

## DEV 6
### NEW-D01 dev-apple-native
Swift/SwiftUI/UIKit/AppKit·ARC·Swift concurrency/actor reentrancy·identity/Observation·scene/복원·권한/entitlement·signing·메모리/성능·호환성. Apple 공식 가이드/WWDC/공식 샘플/Swift 원전 및 실제 앱 설계 사례. 독자 iOS/macOS 앱의 state/cancel/멀티 scene·복원·권한·release-like 빌드, Instruments/실기기. simulator로 실기기 결론 금지.
### NEW-D02 dev-on-device-ai
GGUF/MLX/Core ML/ONNX Runtime/LiteRT 등 포맷과 실제 runtime·지원 op·tokenizer/template/quant(가중치/activation/KV)·GQA/cache·memory bandwidth·prefill/decode/embedding·thermal·runtime contention·모델 전달/검증/복구. 기존 KV 계산·CPU/GPU 분리 가설은 보존. 공식 구현/런타임 benchmark/논문 및 모델 카드 조사. 동일 모델·정밀도·prompt/task/장치에서 여러 runtime의 품질·TTFT/tok/s/메모리/전력/열/취소·동시 요청을 실제 측정; 생성과 임베딩 품질을 구분. 라이선스/서명/지원 조건 기록. 비공개 모델·프로젝트 반입 금지.
### NEW-D03 dev-realtime-graphics
렌더 pipeline·shader/light/material/color space·tone mapping·texture compression·draw calls·GPU memory/lifetime·batching/LOD·frame pacing·WebGL/WebGPU/Three.js 차이·device loss. Khronos/Three.js/GPU vendor 공식 원전·실제 최적화 case. 동일 장면 실제 GPU 렌더/프로파일, visual parity와 FPS/frame time·메모리·장치 지원. 미감은 BIZ와 분리.
### NEW-D04 dev-game-engineering
game loop/fixed timestep/interpolation·input/camera·collision/physics·entity state/AI·persistence/migration·event ordering·simulation·game engine 선택(ECS 등 과잉 방지). Godot/Unity/Unreal/Three.js 등 엔진 구조의 선택 조건과 공개 사례. 독자 플레이 가능한 작은 world: 여러 frame rate, 충돌·텔레포트·pause/restart·NPC interaction·save corruption/restore. 수치 합계 fixture만으로 조작감·물리 성공 선언 금지.
### NEW-D05 dev-sdk-design
public API/ABI/wire/behavior compatibility·type design·default/partial change·composition·extension/plugin/lifecycle·packaging·error/cancel/resource·language ergonomics·docs/diagnostics·version/migration. 실제 우수 SDK/프레임워크(FastAPI/Spring/Stripe 등 공개 원전/코드)의 서로 다른 철학, 작은 사용 코드와 확장 비용. 독립 toy framework 및 서로 다른 소비자 2개 이상, clean install/upgrade, API/ABI/behavior compatibility, AI/사람 DX 비교와 예외. 비공개 개인 프로젝트를 포팅 검증 정본으로 반입 금지.
### NEW-D06 dev-android-native
Android process/activity/Compose/View state·lifecycle·ViewModel/SavedState·permission/background·storage·threading·release build/signing·Macrobenchmark/Baseline Profiles·OS/장치 분화. 공식 Android/Compose sample 및 실제 사례. 독자 앱에서 process death·복원·권한·오프라인·성능 실제 기기 확인. 대형 공식 sample 구조를 작은 앱에 강제하지 않는다.

## NEW-W01 product-release-audit
출시 준비의 독립 감사; 수정/배포/승인은 별도 권한. 연구: 제품 유형별 evidence profile·기능/미감/접근성·실기기/설치/upgrade·data migration·운영·support·privacy·failure recovery·rollback, SRE release 및 실제 postmortem. 실제 독자 RC(웹, 앱, SDK 등의 다른 유형)에서 승인 근거·차단·조건부/기한/담당/rollback·미검증을 구분. CI green, synthetic rule, 평균점수로 필수 결함 상쇄 금지. 실제 검증자와 작성자 분리, 고의 결함/증거 누락 검출.

## 수락
각 후보는 두 reference 분량으로 끝내지 않고 해당 범위에 적합한 지식 구조와 실물 사례, 출처/근접 반례·실제 과업을 확보. 기존 스킬 조합 B 대비 명확한 추가 가치와 무스킬 A 대비 결과/비용을 측정. 후보가 필요한 일을 이미 인접 스킬 조합이 충분히 수행하면 독립성을 재검토하되 임의 삭제 금지. 실제 후보 설치 및 routing smoke/격리 회귀, 활성화 변경은 독립 수락 근거 및 사용자 범위 내에서만.
