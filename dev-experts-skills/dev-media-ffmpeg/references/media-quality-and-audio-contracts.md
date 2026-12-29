# 미디어 품질과 전달 계약
## 입력/출력 계약
ffprobe 등으로 container/streams/codec/profile/pix_fmt/color primaries/transfer/range, dimensions/SAR/DAR, nominal fps vs timestamps/VFR, sample rate/layout/track language/metadata/duration을 파악. 목표 매체/기기에서 재생/편집/자막·투명도·색의 요구 확인. stream copy는 호환되고 필터/정확한 컷/변환이 필요 없을 때 후보; 하드웨어 인코딩은 품질, 지원 기능, CPU-GPU copy, bitrate/latency를 실제 비교한 뒤 선택. 소프트웨어가 더 나은 경우도 있다.
## 타임라인/품질
프레임 수만 맞추지 말고 PTS/DTS, VFR, 시작 offset, duration, A/V sync, 컷 경계, 자막 표시를 검사. 색공간/transfer/range의 metadata와 실제 변환 구분; SDR/HDR의 의도 없는 변환 방지. PSNR/SSIM/VMAF 등이 해당 과제에 맞을 때 보조하되 실제 장면의 떨림·텍스트/가독·색/동작 손실을 직접 비교. 동일 source/target bitrate·quality·시간·device를 기록한다.
## 사운드
peak와 loudness(LUFS), true peak, clipping, layout/downmix, 음성/배경의 마스킹과 A/V sync 구분. [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html)의 loudnorm/ebur128 및 [EBU R128](https://tech.ebu.ch/publications/r128) 원문을 target 플랫폼 조건에 맞춰 사용. 실제 build filter 지원 확인. 정규화는 믹스/감정/명료도 설계를 대신하지 않는다. 사운드/영상 연출은 별도 전문가가 책임진다.
## 실물 검사
권리 확인된 source와 합성 clip을 변환해 output을 직접 재생/프레임/음량/메타데이터 검사. 실제 인코딩·청취 없이 품질 합격 금지. source와 결과 해시·명령/버전·측정 범위 보존. 합성 audio fixture의 RMS/peak 검사는 true peak/LUFS/실제 명료도 테스트가 아님.
