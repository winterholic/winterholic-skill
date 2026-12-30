# FFmpeg: 스트림 복사와 출력 품질 계약
FFmpeg Documentation S08 검색 발췌는 streamcopy가 decode/filter/encode 없이 packet을 복사하며 target container의 요구에 따라 불가능할 수 있음을 설명한다. stream 선택 및 시간축·metadata도 별도다.
## 판단
원본 코덱/컨테이너·track·색·SAR/DAR·timestamp·음향 channel/layout·subtitle을 실제 probe. streamcopy는 호환되는 container 및 필터 없는 변환의 후보. 정확한 컷, resize, compositing, 색 변환·audio mix가 필요하면 해당 stream의 재인코딩/필터를 검토. 원본이 이미 낮은 품질이면 re-encode로 개선된다고 가정하지 않는다. hardware encode는 장치 지원과 quality/bitrate·latency 및 전송 overhead를 비교.
실제 목표 파일의 frame timestamp·duration·A/V sync·seek·색/음향·장치 호환성을 검사. decoded pixel equality는 frame 순서/내용의 특정 증거로만 쓰고 timestamp·metadata·audio equality로 확대하지 않는다. 원본은 보존하고 임시 파일로 검증한다.
## 실물
FFmpeg/ffprobe 7.1.5로 64×48 10fps 1초 합성 영상 FFV1/MKV 생성→copy, codec/dimensions/decoded frame count 대조 및 yuv420p 디코딩 byte equality 통과. 실제 영상의 주관적 품질·색·음향·A/V sync·timestamp·하드웨어 인코딩은 NOT_RUN.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.

## P-C 영상·음향 실물 파일럿 (2026-12-30)
실제 RGB 프레임→H.264/AAC MP4 2편, 24fps 총 1680프레임을 생성하고 ffprobe로 duration/frame count/audio rate 확인했다. 생성 프레임 변화량과 WAV peak는 별도 증거이며 디코딩 후 타임스탬프·sync·색·음질을 보장하지 않는다. 실제 인코딩 결과의 검증을 분리한다. [실제 실행과 한계](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-c-motion-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
