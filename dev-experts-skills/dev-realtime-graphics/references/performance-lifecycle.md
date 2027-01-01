# GPU/CPU 비용과 리소스 수명
Three.js Optimize Lots of Objects https://threejs.org/manual/pages/optimize-lots-of-objects.html 및 Cleanup https://threejs.org/manual/pages/cleanup.html (검색 발췌 확인 2026-12-31). draw/scene node overhead를 줄이는 병합과 명시적 GPU 자원 정리를 설명. shared geometry/material 소유자와 참조 수명을 분리해 사용 중인 자원을 dispose하지 않는다.
| 증거 | 가능 원인 | 실험 |
|---|---|---|
| DPR 낮출 때 큰 개선 | fragment/postprocess/overdraw | 해상도·pass를 한 변수씩 |
| object 수 증가에 CPU 시간 급증 | scene traversal/draw submission | instance/batch/culling |
| 구역 재입장 시 GPU 자원 증가 | texture/material/target lifetime | allocation/disposal 카운터와 heap/GPU 도구 |
| 이동 중 주기적 hitch | 로딩·upload·compile·GC | timeline과 asset prefetch 비교 |
이는 가설이며 profiler로 확증. 60fps 목표의 전체 frame budget 약 16.67ms, 30fps 약 33.33ms; CPU/GPU pipeline overlap 때문에 두 시간 단순 합이 frame interval은 아니다. p95/frame spikes·input latency·long tasks·메모리를 같이 기록한다.
## 최적화 선택
instance=동일 geometry/material의 반복, merge=정적 mesh와 culling granularity tradeoff, LOD=거리/화면 크기와 전환, texture compression=지원 포맷 및 품질, shadow culling/resolution·render target scaling. 이동·개별 상호작용이 필요한 객체를 무분별 병합하지 않는다. React render와 per-frame state/loop의 경계를 두고 resize/DPR 변경·visibility·context loss/restoration·리소스 해제를 검증한다. WebGPU/WebGL feature detection 및 fallback 실제 확인.
## 품질 보존
RG-01 동일 scene/camera/seed/DPR에서 최적화, RG-02 모바일/데스크톱/컨텍스트 복원, RG-03 색/그림자 결함의 최소 수정. 전후 캡처와 frame trace/device/browser/engine/version·비교 조건·미검증을 남긴다. 그림자나 풍경을 없애고 FPS만 개선하는 것을 성공으로 세지 않는다.

## v3: 원인별 비용과 리소스의 권위
frame time에서 CPU simulation/traversal, draw submission, GPU vertex/fragment/shadow/postprocess, upload/compile/GC, compositor/present와 입력 지연을 분리. DPR을 2→1로 줄이면 같은 viewport의 렌더 픽셀 수가 1/4이 되는 기하학적 가정이지만 전체 처리 시간이 1/4이라는 보장 없음. instancing은 draw 수/CPU 비용을 줄일 수 있으나 per-instance culling·material 다양성·shadow pass와 실제 GPU 비용이 남는다. merge는 batch 단위의 bounds·update granularity를 바꿈. GPU timing query는 지원·disjoint·비동기 수집과 측정 overhead를 확인. readPixels/getError 등 동기화 가능 호출을 매 frame 진단 루프에 두지 않는다. 단일 평균 FPS 대신 warm/cold, frame percentile, 최악 scene, long tasks/input latency, 실제 장치 발열/메모리 및 품질 조건을 같이 보고. software renderer 결과로 실제 모바일 GPU 성능을 외삽 금지.
GPU 자산은 owner/lease/shared cache의 lifetime에 따라 release. scene.remove나 JS reference 제거만으로 geometry/material/texture/render target의 실제 dispose가 보장되지 않는다. material dispose가 그 material이 참조한 모든 shared texture의 소유권을 뜻하지 않는다. loader/animation/frame loop/event listener/controls/worker의 취소 및 stale async completion에서 자산이 다시 attach되는 경합을 방지. 동일 region 진입/이탈을 반복하고 실제 자산 allocation 및 release, 남은 cache 정책, pending load 종료를 관측. renderer.info는 모든 GPU 메모리의 완전한 측정 도구 아님. context loss는 자산 소유권과 별개 상태: 렌더 중지, 현재 상태 표시, 복원 시 program/buffer/texture 등의 재생성 또는 engine 복구 계약, 사용자 입력/scene 상태 보존. WebGPU device.lost/feature limits와 실제 초기화 실패를 별도로 처리. fallback은 GPU 구현이 실패했을 때 기능의 축소/대체 UX가 명시된 계약이어야 하며 다른 API 지원만으로 성공 선언하지 않는다.
## 실제 범위
[W3-D 개발 과제](../../../docs/refactoring-plan-v3/pilots/frontend-world-contracts/README.md): 실제 Chromium에서 WebGL context 생성 실패(여러 flag 시도, BindToCurrentSequence failed), Canvas2D ground pixel 출력 및 forced fallback 성공. 이 fixture는 GPU availability를 probe한 뒤 언제나 Canvas2D를 선택하며 GPU scene 구현/실제 context restoration/instancing·LOD·GPU profiling은 없다. 실제 RG-01~03 품질 보존 검증이나 hardware device acceptance가 아니다.
