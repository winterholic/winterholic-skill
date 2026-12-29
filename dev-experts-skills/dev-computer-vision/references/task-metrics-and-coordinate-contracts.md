# 영상 과업과 좌표의 계약
## 입력에서 결과까지
capture timestamp, decoded frame, crop/resize/letterbox, model input, postprocess, 표시 좌표/원본 좌표를 명시. 화면 회전과 aspect ratio, padding 제거, 경계 clipping. 모든 프레임이 필요한 검사와 장면 변화 탐지는 sampling 정책이 다르다. 처리량과 실제 end-to-end latency, dropped frame 및 stale frame을 구분. 유실된 프레임을 정상 negative로 집계하지 않는다.
## 평가
동일 데이터의 클래스별 precision/recall, IoU 기준, detection과 tracking ID 안정성, 이벤트 단위 false positive/false negative. 조명·가림·크기·각도·기기별 slice 및 독립 holdout. threshold는 오탐/미탐의 사용자 비용에 맞춰 선택. 실제 장면과 합성 입력, offline batch와 실시간 device 측정을 구분. 개인 식별·감시 목적을 무단 확대하지 않고 필요 데이터와 보관 범위를 검토.
## 검증
합성 도형의 resize/padding 역변환, 빈 frame·지연·순서, overlap의 좌표 계산과 경계. 실제 영상/모델/장치 없이 detection 품질이나 FPS를 보장하지 않는다. 실제 데이터의 권리와 평가 범위를 기록.
