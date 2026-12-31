# Lantern discovery — W2-B joint development task
2026-12-31. 자체 합성 과제, sealed holdout 아님. 가상 공간에서 작은 탐험 캐릭터가 따뜻한 색의 물체를 발견하는 6초 장면. 목표: 형태/공간 읽기, 상태 변화, 시점, 샷/음향 시간축의 계약을 서로 연결한다. 실제 고객/작품/게임 데이터 없음.
## 제작 결정
- 3D: 자체 analytic ray-sphere/plane renderer, linear shading + sRGB 출력. 동일 카메라/형태에서 flat vs directional diffuse/specular 및 근사 접촉 그림자를 비교. glTF BRDF, 물리 광원/전역 조명, 실제 DCC·GPU 엔진 아님.
- 캐릭터: 구체로 만든 rigid 조형, 이동과 발 위치의 간단한 주기적 변화. 실루엣과 거리/시점의 역할, 실제 skeletal skinning/IK/foot lock/관절 변형·복잡한 연기 아님.
- 모션: 접근 구간의 위치 변화와 반복 움직임, 컷 이후 정지. 실제 브라우저 입력 중단/상태·reduced-motion 및 연기 quality는 미검증. 선형 이동은 제한된 실험 선택.
- 영상: 24fps, [0,48) 공간 소개, [48,96) 접근, [96,144) 발견. 카메라를 좁히며 의도를 강화하는 가설. 같은 피사체의 위치/형태가 유지되는지 세 샷 표본에서 관찰. 실제 전체 시간축의 관객 이해/편집 완성도 평가 아님.
- 사운드: 자체 합성 사인파 bed와 두 cue(프레임 48/96, 330/660Hz, 0.5초 envelope), stereo mix. 음악/샘플/음성 외부 권리 없음. 의미·음색·공간/마스킹·청취 선호는 실제 청취 없이 확정하지 않음. cue는 샷 경계에 맞춘 샘플 단위 계약이지 실제 플레이어 latency/AV perceptual sync 시험은 아님.
## 재현
`OPENBLAS_NUM_THREADS=1 python pilot.py` (Python, NumPy, Pillow, FFmpeg/ffprobe libx264+AAC). output/에 pilot.mp4, lighting.png, shots.png, bed.wav, cue.wav, mix.wav, report.json, loudness.txt 생성. 320×180 144 frames, 6.0s, 48kHz 288000 sample frames, stereo. 영상/오디오 stream duration 차이 < 1 frame, frame count/rate, audio sample rate/channels 검사. ffmpeg ebur128 측정 WAV mix: -26.7 LUFS integrated, reported true peak -14.9 (ffmpeg 표시 dBFS, true-peak 측정 모드), sample peak -14.8698 dBFS. 짧은 6초 LRA 수치는 대표 다이내믹 지표로 사용하지 않음. 방송 R128 적합성 주장 없음. 결과물은 재현 소스만 커밋, 생성 파일은 로컬 제공.
## 관찰 및 실패/반증
3개 샷 contact sheet 직접 관찰: 캐릭터와 대상의 크기가 점차 커지며 주제 집중, 바닥과 배경이 단순해 장소/세계의 특성은 거의 없음. 표정/자세/접촉의 물리성이 약하며 발이 미끄러질 수 있음. 동일 geometry/camera의 flat/directional 변경 픽셀 3380개. 처음 평균 전체 픽셀 차이 >2 검사는 1.26148로 실패했다. 작은 주체가 차지하는 면적에 의존하는 잘못된 기준이므로 변화 픽셀 >1000이라는 좁은 변화 존재 확인으로 바꿈. 미감의 우열을 자동 판정하지 않는다. 실제 전체 영상 시청/오디오 청취/사용자 반응/독립 블라인드/실제 DCC, glTF validator, 엔진 import, 성능, 실기기, 설치/라우팅은 NOT_RUN.
