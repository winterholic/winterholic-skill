# 음향의 지각·의미·공간·시간·믹스·전달
2026-12-31 · W2-B 신규 후보 심화. 수락/자동 라우팅 비활성 유지. 소리는 주변 세계·행동·인과/감정·시간을 표현한다. 음량/주파수 숫자로 품질을 단정하지 않는다.

## 1. 역할과 상대적 지각
대사/안내, 환경 bed, Foley/행동, 상태 cue, 음악의 역할은 다르며 무음/간격도 표현. 트랜지언트/attack은 사건 시점을, sustain/release·tail은 질감·거리/잔향을, 주파수와 harmonic/noise·변조는 물체/공간 성격과 차이를 드러낼 수 있다. 높은 소리가 항상 친절하거나 낮으면 위험이라는 식은 금지. 환경·기대·문화·장치 및 반복에서 의미가 달라짐. 반복 작업에는 구별되지만 피로가 적은 cue, 발견은 환경과의 대비 및 실제 성공에 연결. 입력 수락과 완료의 소리는 다른 사건이며 mute해도 정보/기능 보존.
거리/공간은 level, direct/reflected 관계·delay/reverb, filtering·occlusion, 방향과 stereo/binaural cue가 실제 scene에서 형성. pan만으로 물리적 공간을 보장하지 않으며 headphone/mobile/mono/스피커 확인. 스타일화 게임에 물리 사실성 강제 금지. 지역별 환경음과 경계 fade/loop, NPC/물체 움직임의 Foley timing, 청각 과민/피로 및 mute/volume, 중요한 cue의 시각 대안.

## 2. 마스킹과 믹스
동시 소리는 시간/주파수·공간·청각 대비를 두고 경쟁. 대사 명료성이 나쁘면 볼륨만 올리지 않고 겹치는 편곡/트랜지언트/중저역·reverb tail·배치, EQ/ducking/compression·gain staging 비교. 과한 압축/ducking은 말의 흐름·음악 감정을 훼손하거나 pumping을 만들 수 있음. 실제 환경에서 대사/효과의 이해와 감정/음량 관찰. 비교 시 가능한 음량을 맞추고 동일 콘텐츠/조건에서 청취. solo stem·mix·mono sum/phase·기기 확인. 높은 level의 선호 편향과 peak가 낮아도 지나친 다이내믹이 있을 수 있는 경우 구분. 안전한 낮은 재생 음량, 갑작스러운 큰 소리와 지속 과음 회피.

## 3. 이벤트와 loop
event의 실제 의미 상태, 발생/종료·취소 조건, 중복/priority, voice limit 및 steal/fade, variation group·간격, 공간, loop/crossfade, bus routing, mute/volume 및 대체 cue. 동시 신호는 중요도와 의미로 결정. 재생 제한/랜덤 변주로 중요 신호를 잃지 않는다. 네트워크 수락/미확정/성공·오류를 구분, background/resume·장치 전환·브라우저 gesture/autoplay와 실제 latency/resource release. 음악 전환은 beat/bar 또는 긴급성, 중요한 상태 cue를 마디까지 불필요하게 지연 금지. loop의 sample continuity/phase·envelope/잔향과 반복 청취, crossfade의 리듬 확인. 짧다는 이유로 seamless loop 인정 금지.

## 4. 계측과 납품
sample peak=discrete sample 최대(dBFS), true peak=sample 사이 reconstruction의 최대 추정(dBTP), RMS=에너지 지표. LUFS는 가중/채널/시간·gate의 programme loudness 관측, 주관 음량/명료성 인증 아님. EBU R128 v5.0의 방송 target -23 LUFS, Loudness Range 및 Maximum True Peak; EBU Mode의 momentary 400ms/short-term 3s/integrated 시작~끝. 매우 짧은 콘텐츠·무음/gating과 LRA 관측 구간을 확인. 방송 기준을 웹/game/streaming에 일괄 적용 금지. 플랫폼 규격·codec 후 true peak/loudness·metadata, sample rate/bit depth/channels, dither/normalization·headroom/mono downmix, source/master/stems·license. 실제 기기/mute/captions·AV sync/출력 지연 별도.
## 5. 제한적 실물
[공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md): 오리지널 사인파 bed와 cue, 6초 WAV/stereo mix. cue frame 48/96과 샘플 96000/192000, envelope 시작 0·finite unclipped. FFmpeg ebur128 mix -26.7 LUFS, true peak 보고 -14.9, sample peak -14.8698 dBFS. 방송 합격/실제 청취/마스킹·공간·loop 품질의 증거 아님. AAC 출력의 재측정 및 플레이어 latency 미검증. 6초 LRA를 장시간 다이내믹에 일반화 금지. 외부 음성/음악/샘플 없음. SD-01~03의 환경음·실제 대사 mix/이벤트 재생·반복 청취와 독립 평가 남음.
## 원전
EBU https://tech.ebu.ch/publications/r128 (v5.0 2023-11-21 공개 소개), https://tech.ebu.ch/loudness/ (metering/보충 규격 관련 본문) 2026-12-31 직접 열람. PDF 전문·ITU BS.1770 전체 및 meter compliance test set 미실행. 기존 청각 원전 전체/작품 청취 미완료.
