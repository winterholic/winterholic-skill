# 미디어는 시간·포맷·품질의 계약
원전 후보 [FFmpeg](https://ffmpeg.org/ffmpeg.html), [ffprobe](https://ffmpeg.org/ffprobe.html) (전문 재확인 대기). 실제 설치 build의 codec/filter 지원 확인.
## 시간
PTS는 표시, DTS는 디코딩 순서; time base 단위를 초로 환산. CFR/VFR, 시작 offset, audio sample rate, keyframe/GOP 및 seek. 서로 다른 입력의 duration/stream 시작점을 확인하고 concat/remux/transcode 선택. stream copy는 빠르나 codec/container 호환, 정확한 cut, filter 필요 여부에 제한. 프레임 수/fps만으로 가변 프레임 duration 추정 금지.
## 화질/비용
색 공간/transfer/range, chroma, pixel format/HDR metadata, 해상도/aspect ratio·rotation, audio channel layout/loudness. hardware encoder는 속도/전력/품질/호환 비교, 무조건 우선 아님. 실시간은 queue/segment age·손실·재연결·disk budget.
## 검증
자체 생성 테스트 영상의 ffprobe stream/타임라인·decode 성공·예상 지속시간 검사. 합성 영상은 화질 평가나 실제 RTSP/하드웨어 가속 검증이 아니다. 로그/exit code와 산출물의 실제 decode를 구분.

## v3 판단 — 적용 조건과 실패 반례
[FFmpeg](https://ffmpeg.org/ffmpeg.html). input -ss는 seek point를 찾고 transcoding의 accurate_seek는 불필요 구간을 decode/discard할 수 있으나 streamcopy에서는 보존될 수 있다. nominal duration만으로 컷 정확도를 판단하지 말고 PTS·첫 decode frame·audio offset 확인. concat demuxer는 stream 구조·codec·time base 호환 전제. CFR/VFR, SAR/DAR, color primaries/transfer/range, audio sample rate/channel layout 확인. HDR·가속 장치·RTSP 별도.
