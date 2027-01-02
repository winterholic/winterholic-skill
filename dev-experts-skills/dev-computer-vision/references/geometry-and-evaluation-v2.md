# 비전: 영상이 만들어지는 경계와 평가
원전 후보 OpenCV [calib3d](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html) (이번 전문 미확인). 실제 camera calibration은 장치와 사용 거리/해상도별로 검증.
## 좌표
pixel/normalized, crop/resize/letterbox, 원본과 모델 입력, 렌즈 distortion, world/camera 좌표. 예: 640×480을 640×640으로 letterbox하면 상하 pad 80; 모델 y=100은 원본 y=20. scale/pad/반올림/클램프를 기록하고 역변환. calibration reprojection error가 낮아도 장면/거리 일반화 별도.
## 평가
detection precision/recall, IoU matching, class별·조명/가림/거리별 성능. confidence는 자동으로 보정된 확률이 아니다. tracking ID switch/occlusion·시간 간격. 프레임 skip/motion gate는 비용 절감과 짧은 이벤트 누락의 교환; 모든 프레임이 필요한 요구도 있다. latency는 capture→decode→infer→결과, fps/queue age와 dropped frames 구분. 영상 접근·보존·개인정보 정책.
## 검증
합성 이미지의 실제 OpenCV padding 및 좌표 산술 검증. IoU fixture는 미실행. 실제 카메라/데이터셋/모델/추적/장치 부하는 별도.

## v3 판단 — 적용 조건과 실패 반례
640×480 원본을 320×320 letterbox로 변환하면 scale=.5, padY=40. 모델 박스 (50,60,150,140)는 원본 (100,40,300,200). 단순 y×1.5는 오답. 정수 반올림·비대칭 padding을 metadata로 보존. confidence는 보정된 확률이 아닐 수 있다. frame PR 외 event recall·false alerts/hour·capture-to-event latency를 측정. motion gate/frame skip은 정지 대상·짧은 사건 누락을 검증. 실제 카메라/모델 평가는 별도.
