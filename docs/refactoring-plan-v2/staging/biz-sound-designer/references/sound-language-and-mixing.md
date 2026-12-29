# 청각 문법, 공간과 믹스의 판단
## 1. 사운드의 역할을 분리
| 층 | 의도 | 설계 선택 | 실패 |
|---|---|---|---|
| ambience | 장소·시간·거리감 | 지속/간헐 이벤트, 근·원거리, 변화하는 밀도 | 너무 짧은 루프, 모든 지역 동일 |
| Foley/SFX | 행동의 물성·인과 | 접촉/재질·공격음/감쇠·타이밍 | 행동보다 늦거나 무관한 소리 |
| UI cue | 상태·확인·오류 | 짧은 음형/음색 차이, 시각 동시 피드백 | 매 클릭 고음·과잉 반복, 소리만 전달 |
| 음악 | 감정/전개·기대/여운 | 모티프, 편성/리듬, 장면별 진입·퇴장 | 무한 반복·대사 마스킹 |
| 대사 | 정보와 연기 | 명료도, 위치/공간, 호흡·침묵 | 음량만 높이고 발음/편집 문제 방치 |

무음 역시 연출 선택이다. 공포·집중·안도·조용한 탐색에서 소리가 없거나 늦게 시작하는 것이 가치일 수 있다. '따뜻한 소리'를 보편적으로 특정 주파수로 정의하지 말고 음색·잔향·어택·강약·상황을 대조하여 평가한다.

## 2. 주파수와 시간의 겹침
서로 다른 신호가 같은 시간/대역에서 경쟁하면 마스킹 가능성이 커진다. 볼륨, 배열, 음역, EQ, 공간 배치, ducking을 각각 선택한다. 대사 명료도를 위해 음악을 무조건 음소거하지 않는다. sidechain compressor는 검출 신호로 다른 버스의 레벨을 낮출 수 있고 attack/release가 너무 짧으면 pumping, 길면 메시지 시작/복귀가 지연될 수 있다. 디지털 peak와 사람의 체감 loudness는 다르다. sample peak, true peak, integrated/short-term loudness를 혼동하지 않는다. EBU R128의 -23 LUFS는 방송 프로그램 정규화 권고의 맥락이며 웹 광고·게임·음악의 보편 목표가 아니다. 대상 매체 요구를 별도 확인한다.

## 3. 상호작용/공간
cue sheet: event_id, trigger, sound role, priority, bus, spatial/nonspatial, concurrency limit, variation, retrigger/cooldown, loop/exit, fallback/mute, rights. 환경음은 장면 전환 시 갑작스러운 끊김/중복을 방지하고 시작/정지와 앱 백그라운드를 검증. 공간 음향의 거리/감쇠·occlusion은 위치를 알려주는 역할과 실제 장치/엔진의 지원 범위를 분리. 모노·스테레오·작은 스피커·헤드폰에서 대사/피드백 판독을 각각 검사. 소리 비활성화 시 필수 기능이 유지되어야 한다.

## 4. 실제 비교 과제
동일한 6초 합성 음향에서 높은 배경 레벨과 이벤트 구간의 배경 감소 버전을 제작한다. ../../examples/audio_mix_fixture.py는 음악/대사의 실제 품질이 아니라 합성 신호의 레벨·타이밍·peak를 비교하는 교육용 예제. 독립 청취자와 실제 음성/환경/게임 장면 비교 전 명료도·미감 향상을 단정하지 않는다. 반복 환경음은 seam, 음량 급변, 반복 인지·피로를 실제 재생에서 검사. 출처·권리·생성 도구·사용 범위/크레딧을 기록하고 무허가 음원을 복제하지 않는다.

## 5. 원전
- [EBU R128](https://tech.ebu.ch/publications/r128): 프로그램 loudness 및 true peak descriptor, 방송 범위. 공개 소개 확인.
- [Godot Audio buses](https://docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html), [AudioEffectCompressor](https://docs.godotengine.org/en/stable/classes/class_audioeffectcompressor.html): bus 분리·clipping·sidechain ducking. 공식 설명 일부 확인.
- 후속 연구: Wwise/FMOD 구현·공개 게임 사운드 breakdown, 청각 masking/공간 연구, 실제 서로 다른 장르의 청취와 비교. 본 문서의 합성 과제는 효과 입증이 아니다.

## 심층 판단과 실물 과제
[evidence-deep-dive.md](evidence-deep-dive.md) — 이번 원문 대조에서 보강한 판단, 조건, 가까운 반례와 실행 가능한 비교 과제. 관련 질문에만 참조. 신규 후보는 staging 유지.
