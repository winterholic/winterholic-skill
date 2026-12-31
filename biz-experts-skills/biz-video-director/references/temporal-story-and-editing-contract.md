# 시간축의 관객·서사·샷·편집·제작
2026-12-31 · W2-B 신규 후보 심화. 수락/자동 라우팅 비활성 유지. 영상의 목적은 도구/프레임 수보다 관객이 시간에 따라 알게 되고 느끼고 이해하는 경험이다.

## 1. 이야기와 샷의 최소 단위
관객의 시작 지식/기대, 각 beat에서 새롭게 알게 될 것, 감정의 변화·실제 사실/증거, 다음 행동을 나눈다. 제품 광고는 가치와 실제 결과의 증거, 정보 설명은 원리/전제·예외와 이해 시간, 다큐는 근거·시점·재현과 기록의 구분, 게임 트레일러는 세계/행동/스케일/실제 플레이와 연출의 구분. 특정 빠른 컷/효과/voiceover를 성공 조건으로 강제하지 않는다. 정보만 나열하면 관객이 목적과 변화를 이해하기 어렵고 장식 컷이 이를 해결하지 않는다.
wide는 공간/관계와 시각적 약속, medium은 행동과 주변, close는 실제 감정/핵심 변화·결과. 거리 변화가 정보량/시선/상대 크기를 바꾸지만 모든 장면이 wide→medium→close일 필요 없음. close로 먼저 질문을 만들고 나중에 공간을 공개할 수도 있다. 시점, 관객이 아는 정보, 길이와 화면/발화의 실제 읽기 시간으로 선택. 인서트는 정보·인과 또는 감정을 만들 때 의미 있음. 원본이 없거나 생성 영상으로 사실적 사건을 보여주는 경우 합성/재현임을 오인시키지 않는다.

## 2. 연속성과 소리의 선후 관계
컷은 정보/감정/관점의 전환. 축/시선/행동·물체 위치 및 빛·시간대·상태를 이어 관객이 새 shot에서도 관계를 읽게 한다. 축을 넘거나 불연속은 의도적 문법일 수 있으나 혼란의 비용·새 기준점·관객 질문 확인. match cut/graphic relation, sound bridge, 시선·행동의 연결, 의도적 정적/여백. 프레임 단위 맞춤이 서사적 연속성을 보장하지 않는다.
Adobe Premiere J/L split-edit: 다음 shot 음향을 먼저 들려주면 장소·인물을 기대하게 할 수 있고, 이전 shot 음향을 다음 영상까지 이어 남은 의미/공간을 보존할 수 있다. 화면 사건과 음향의 원인/발화자를 오인시키지 않는지 비교. 중요 정보는 mute/captions 및 영상만으로도 필요한 대안. 모든 컷에 J/L 적용하거나 길이를 자동 정답으로 판단 금지. 발화/음악/효과를 분리하고 cut/transition/ducking/ambience continuity의 실제 청취.

## 3. 제작·납품
treatment와 beat map, storyboard/animatic, shot list/frame range, media manifest/rights, edit timeline, mastering/QC의 책임 구분. shot마다 시작/끝(half-open), rational fps/timebase, 화면 비율·safe zone/caption/타이틀, source/version/권리·필수 사실, camera/light/continuity/오디오 관계, 허용 편집·수정 계약. VFR source, audio sample rate, encoded PTS/duration/priming, duplication/drop, subtitle timing 및 실제 플레이어 검사. 24fps·48kHz는 정확히 2000 samples/frame이지만 다른 rate에는 integer samples/frame이 성립하지 않을 수 있으므로 타임베이스로 처리. HDR/SDR, color primaries/transfer/range, 플랫폼 encoding/재생 조건. ffprobe duration 일치가 지각 sync/caption/색 정확성을 보장하지 않음.
생성 영상은 시간축 일관성·구도·가짜 텍스트/변형·물리/인과 및 동의/권리 위험을 실제 프레임/재생에서 확인. 실제 촬영/3D/코드/이미지/생성 소스 선택은 표현·수정/재현·비용·권리. 9:16/16:9에서는 필요한 정보와 시선 흐름을 재구성. 20초 홍보와 50초 설명은 같은 제품 사실을 유지하되 다른 관객의 정보 공개와 페이스. 화면 녹화가 기능 사실을 보여준다고 좋은 연출이 되는 것은 아님.
## 4. 실물과 한계
[공통 실물](../../../docs/refactoring-plan-v3/pilots/lantern-discovery/README.md): 6초 24fps, 0–48/48–96/96–144 세 shot. 공간 소개→접근→발견의 가설. contact sheet에서 캐릭터/대상의 면적과 관계 변화 관찰. 단순 바닥·배경·구체여서 세계관/감정/사건의 증거가 약하고 마지막 shot은 더 가까워질 뿐 풍부한 발견 행동이 없다. 기술 시간축의 제한적 검증, J/L 컷/음성/자막/세로 재구성/전체 시청 및 관객 이해·독립 비교/원전 작품 시간축 관찰 없음. 원래 20/50/30초 과제 미완료.
## 원전
Adobe https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html (2026-12-02 갱신, 관련 본문 2026-12-31 열람). 기존 Blender Studio storyboard 발췌는 전문/영상 미열람 유지. 원본 자산 재배포 없음.
