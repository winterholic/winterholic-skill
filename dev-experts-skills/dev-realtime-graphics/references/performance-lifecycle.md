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
