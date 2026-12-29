# 렌더링 품질과 GPU 리소스 수명
## 1. 색·빛·공간 파이프라인
좌표계와 camera/view/projection, depth·culling·blending, geometry/normal·texture/color space, material/lighting·tone mapping·output transform을 분리한다. sRGB 텍스처의 color data와 normal/roughness 등 non-color data를 같은 변환으로 처리하지 않는다. 실제 renderer/version의 color management 확인. 그림자 문제(접지/alias/bias)와 geometry·노멀·재질 문제를 동일 camera에서 한 변수씩 비교. stylized rendering은 정상 선택이며 물리적 정확성만 강제하지 않는다.

## 2. 병목과 선택
| 관찰 | 가능한 원인 | 비교 검증 |
|---|---|---|
| 객체 많을수록 CPU frame 증가 | scene traversal, draw submission, JS allocations | instance/merge, static transforms, profiler |
| 해상도 높일 때 GPU 비용 급증 | fill rate, postprocessing, shadow/render target | DPR/target resolution, same scene |
| 이동 중 간헐 hitch | load/decode/upload, shader compile, GC | cold/warm, preloading budget, trace |
| 장면 전환 반복 시 메모리 증가 | texture/geometry/render target 소유권 | load/unload cycle, resource tracking |
| 보이는 물체 수가 적은데 느림 | shadow pass, hidden work, shader complexity | pass별 측정, 실제 draw calls |
draw call 수만으로 GPU time을 확정하지 않는다. batching/instancing은 동일 재질·geometry·변환/가시성 조건에서 유리할 후보. merge는 개별 제어·culling·재질 다양성 비용이 있다. LOD는 화면 크기·전환 pop·실루엣/게임 가독성에 맞춘다. texture 메모리는 디스크 압축 크기와 다르며 format/mipmap/크기/장치에 따라 계산한다. 그림자·광원·카메라·시각 feedback을 삭제하여 속도만 개선하지 않는다.

## 3. 자원 소유권
scene graph에서 remove했다고 GPU resource가 자동 해제된다고 가정하지 않는다. geometry/material/texture/render target의 생성·공유·소유·해제 책임, loader의 비동기 완료 후 이미 폐기된 scene에 반영되지 않는 계약. 공유 자원은 마지막 사용자가 해제. renderer 내부 캐시와 실제 누수를 구분; 전환 여러 번 이후 안정화 여부와 context loss/recovery를 검사. React의 state update와 frame loop를 분리하고 unmount에서 소유한 구독/animation/resource를 정리. capability 확인 없이 WebGPU를 강제하지 않으며 fallback의 시각/기능 범위를 명시.

## 4. 실제 비교 과제
RG-01 동일 camera/scene/resolution에서 객체 수·draw calls·CPU/GPU frame time/p95·메모리와 스크린샷. instance/merge 적용 전후에 pick/animation/LOD·그림자·실루엣이 유지되는지 확인. RG-02 실제 기기/브라우저의 resize/DPR/context loss와 자원 재생성. RG-03 색공간/normal/lighting 단일 변수의 가까운 실패와 의도된 stylization. 실제 WebGL/WebGPU device profile 없이 성능 향상 단정 금지.

## 5. 원전
[Three.js Optimize Lots of Objects](https://threejs.org/manual/pages/optimize-lots-of-objects.html), [Cleanup](https://threejs.org/manual/pages/cleanup.html), [How to dispose of Objects](https://threejs.org/manual/pages/how-to-dispose-of-objects.html): 객체/merge의 비용과 GPU 자원 해제, 공유/내부 resource의 차이. 공식 예제/설명 일부 확인. 후속: WebGPU/WGSL/Khronos glTF 및 장치 호환, 실제 샘플 scene/profiler와 독립 실물 평가.

## 심층 판단과 검증
[evidence-deep-dive.md](evidence-deep-dive.md) — 원문 대조, 구현 반례, 제한적인 실행 fixture와 실제 검증의 경계. 관련 질문에서만 선택적으로 읽는다. staging 상태 유지.
