# 이벤트, 믹싱, 전달 규격
## 인터랙티브 사운드 계약
이벤트 ID, 의미 상태, 시작/종료 조건, 재생 우선순위, 동시 발생·중복 제한, 변주 그룹, loop/crossfade, 위치/거리, mute/volume, 대체 cue를 명시한다. 클릭과 서버 성공은 다른 이벤트다. 알림 우선순위는 중요한 신호가 반복 환경음에 묻히지 않도록 하고 한도 초과 시 조용한 기존 음원을 fade/replace하거나 발생을 제한한다. 같은 이벤트의 반복 간격과 랜덤 변주는 실제 청취로 확인한다.
음악 전환은 state와 박/마디/구간 또는 즉시 전환 조건을 함께 정의한다. 긴 전환으로 중요한 피드백을 늦추지 않는다. loop 끝과 시작의 불연속, DC offset, 잔향 꼬리, 리소스 해제, 장치 재개를 검증한다.
## 측정과 납품
EBU R128 https://tech.ebu.ch/publications/r128/ (2026-12-31 공식 v5.0 소개 및 EBU loudness metering 관련 본문 직접 열람, PDF 전문 미열람). 프로그램 음량 정규화에 -23 LUFS와 LRA 및 최대 true peak를 다룬다. 방송 기준을 모든 웹·게임·스트리밍에 강제하지 않고 실제 전달 플랫폼 규격을 확인한다. LUFS integrated는 프로그램 전체, short-term/momentary는 다른 시간 구간, dBFS sample peak와 dBTP true peak는 서로 다른 관측이다. RMS/peak/LUFS 하나로 명료성·좋은 음악을 판단하지 않는다. 목표·허용치·측정 도구·버전·채널·길이·실측 결과를 함께 기록한다.
## 자산과 권리
원본 source/creator/license/허용 사용·수정/표시 조건, stem 및 합성/녹음 방식, sample rate, channel, duration, loop point, loudness 결과를 기록. 제작 가능성이 불명확한 샘플/목소리/음악은 승인된 대체 자산을 사용한다. 권리 정보 없이 공개 배포 금지.
## 검증
SD-01~03: 실제 세 환경 30초 loop, 영상 두 믹스, 과다 신호 수정. audio-only와 영상 결합, mute·mono·반복, 발화 청취, sync, clipping/true peak/LUFS를 별도로 확인한다. 수치 데이터가 없으면 청취 평가와 측정을 모두 NOT_RUN으로 둔다. 이벤트 정의가 올바르다는 정적 검사만으로 소리가 좋다고 주장하지 않는다. 독립 비교 전 자동 라우팅 비활성.

## v3 측정/실물
6초 WAV mix FFmpeg ebur128 측정 -26.7 LUFS, true peak mode 보고 -14.9, sample peak -14.8698 dBFS. 방송 target이나 미감 합격 아님. 짧은 LRA 대표성 및 encode 후 측정·청취/장치/긴 loop 검증 남음. `psychoacoustics-event-mix-and-delivery.md`와 [공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md).
