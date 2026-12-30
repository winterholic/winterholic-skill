# 컴퓨터 비전: 영상의 좌표계·시간축·측정 단위를 연결한다
OpenCV geometric transform S05는 도구가 제공한 재구성 문서 14–20행으로 역방향 pixel sampling을 설명한다. 원문 전문이 아니므로 구현 세부와 interpolation 지원은 설치 버전 확인.
## 공간과 시간
원본 W×H, resize/crop/letterbox, model box, 표시 좌표의 변환을 명시. 비율을 유지하며 padding한 입력이면 원본으로 역변환할 때 padding을 제거하고 실제 scale을 나눈다. half-open box와 inclusive endpoints를 혼용하지 않는다. 예: 원본 80×40의 [20,10,40,20) 흰 사각형을 40×20 nearest resize하면 [10,5,20,10). 일반 fractional 좌표 및 bilinear/회전은 별도 검증한다.
실시간 제품에서 처리 FPS와 frame age, source timestamp, drop/stale를 구분한다. 모든 frame이 필요하지 않은 과업도 있지만 검사·계수·짧은 사건에는 sampling 손실이 발생할 수 있다. detector confidence는 보정된 확률이 아닐 수 있으며 임계는 검증 데이터·오탐/미탐 비용·사용자 검토 요구에 맞춘다. frame 단위와 event 단위의 precision/recall, IoU 및 작은 물체·가림·조명 slice를 따로 보고. 합성 도형은 실제 인식 평가가 아니며 개인 식별/무단 감시를 범위에 넣지 않는다.
## 실물
OpenCV 4.13.0 nearest resize 실제 pixel bounding box 일치. 실제 모델, 영상, 장치 inference·추적·throughput NOT_RUN.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.

## 2차 실행 검증 (2026-12-30)
OpenCV 실제 nearest-neighbor 축소에서 반열린 사각형 [20,10,40,20]이 [10,5,20,10]으로 변환됨을 검증했다. 이 정수 배율 사례를 일반 crop, padding, letterbox, rounding, interpolation, augmentation의 좌표 보장으로 확대하지 않는다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.
