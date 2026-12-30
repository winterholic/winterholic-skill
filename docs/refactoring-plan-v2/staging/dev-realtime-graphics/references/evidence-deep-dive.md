# 실시간 그래픽: 비용 구조와 GPU 자원 소유권

## 자원은 scene graph와 독립적이다
Three.js 공식 disposal 문서(S06, 3–42행)는 geometry/material/texture/render target 등의 해제 계약, 공유 자원, ImageBitmap의 별도 책임, 내부 캐시의 재사용을 설명한다. mesh 제거가 geometry/material 해제를 의미하지 않고 material 해제가 texture를 자동 해제하지 않는다. 실제 엔진 버전별 API 확인.

예: 나무 200개가 동일 texture와 geometry를 공유한다. 한 나무를 제거하면서 texture를 해제하면 다른 나무의 성능/표현에 영향을 줄 수 있다. scene 단위로 오래된 자원만 제거하되 공유 소유자가 있으면 유지한다. 비동기 load가 scene 폐기 후 완료되면 결과를 scene에 붙이지 않고 해당 소유권을 정리한다. resource count가 0이 아니라고 무조건 누수로 판정하지 않는다. 장면 교체 반복 시 안정화/증가 추세와 실제 GPU/CPU footprint를 함께 측정한다.

## 성능과 외형의 트레이드오프
- CPU: scene traversal, JS allocation, draw submission, animation/update. 동일 geometry/material 반복 시 instancing을 고려하되 개별 pick/animation/culling 계약 유지.
- GPU: pixel 수, overdraw, lighting/shadow passes, texture format, shader complexity. 해상도 반으로 줄일 때 대상 면적은 대략 1/4이지만 전체 GPU 시간도 1/4이라고 추정하지 않는다.
- memory: uncompressed RGBA8 texture의 단순 2D base-level bytes = w×h×4. 완전 mip chain은 큰 정사각형에서 약 4/3 배, 압축/정렬/render target/MSAA/driver overhead는 별도.
- quality: 광원 방향·그림자 접지·silhouette·색공간·장면의 의도를 before/after 동일 camera에서 확인. 배경/그림자 삭제가 유일한 최적화는 아니다. 실제 저사양 기기에서 동적 해상도, LOD transition, hitch 및 이동 입력 비교.

## 검증
공유 fixture의 reference ownership 모델은 중복 acquire/release, 마지막 소유자 해제, 무효화된 scene의 late load를 검증하는 추상화다. 실제 Three.js dispose, context loss 또는 GPU 성능은 미실행. 실제 엔진에서는 resource ledger/renderer.info와 profiler, 시각 캡처, 동일 장면 전후 실측을 사용한다.

## 근거 범위
원문 접근 수준과 위치는 docs/refactoring-plan-v2/evidence/deep-native-20261230/source-registry.tsv 참조. 기존 reference 전체 및 실기기/독립 평가 미검증. 예시는 자체 작성.

## P-B 탐험 실물 파일럿 (2026-12-30)
실제 연속 위치에서 2.5D 투영 SVG를 생성·래스터화했다. 객체 중심 depth sort에서 캐릭터가 가려지는 사례를 확인하고 상단 표식을 추가했지만 근본 가림·실루엣 문제는 남는다. 실제 depth buffer/GPU draw call·frame pacing·자원 소유권과 혼동하지 않는다. 장면과 기기 고정 후 실제 엔진으로 비교 필요. [실행 근거와 한계](../../../evidence/phase3-pilot-b-exploration-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미실행.
