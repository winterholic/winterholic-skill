# Frost trail — W2-C public development task
2027-01-01. 자체 합성 실험, 실제 프로젝트/holdout 아님.
## 게임 설계
다섯 노드의 두 경로 구조(분기 6 edge, 선형 4 edge), 같은 시작 에너지 10. 선형과 분기의 edge 비용/최단 경로도 달라서 순수 topology의 인과 비교는 아니다. 이동 비용 공개 assist, Grove NPC 인사(필수 quest 없음), Lake/Lookout 기록 중복 방지, 에너지 부족 시에도 무료 귀환 및 기록 보존. 무료 귀환은 자원 손실 위험과 루프의 긴장을 낮춘다. 휴식/발견 가설이지 생존 도전 증거 아님. 인사는 1회 상태 변화뿐, 실제 NPC 연기/지능 없음. 모드 변경은 자동 귀환, 기록 보존. 연속 이동/3D·카메라·충돌·저장/재접속 없음.
## 교육 설계
독립 활동으로 양쪽 이동 비용을 합산해 남는 에너지를 계산하고 reserve 충족 여부를 선택. 음수 remainder는 실제 에너지가 음수가 된 것이 아니라 계획 부족분으로 실행 불가를 뜻하는 합성 계산. optional worked example, 오류별 피드백(계산 vs reserve), 힌트와 재시도, 새 수치의 4개 공개 문제. 힌트/첫 시도 결과 분리. 게임 진행/공유 강제 없음. 예제 열람은 집계하지 않고 동일 산술 구조·정해진 데이터이므로 first-attempt unhinted는 앱의 좁은 지표이며 완전 독립 수행/전이/학습 효과 아님. 실제 학습자/교과 전문가·지연 평가/채점 신뢰도 미검증. 원래 ID-01 실제 spreadsheet 재계산 과제 대체 아님.
## 실제 실행
[trail.html](trail.html), [test_trail.py](test_trail.py). Python Playwright + 시스템 Chromium. 4 widths 320/390/768/1440 × 2 mode = 8/8 browser scenarios PASS. 에너지 고갈 후 이동 차단/복귀 및 기록 유지, 중복 방지, 선택적 NPC, reserve 경계/음수, 빈 입력·오답/힌트 및 나머지 3문제 first-attempt, keyboard Enter movement(직접 focus), document overflow/page error 확인. 실제 desktop screenshot 관찰. 지도 전체 텍스트 대안/스크린리더·포커스 복귀·모바일 실제 키보드/음수 입력 편의·시각 대비 전체 미검증. 노드 버튼 재생성 시 focus 유지 개선 필요. 실제 플레이어 선택·재미/학습자 결과 NOT_RUN. A/B/C, holdout 및 후보 설치/라우팅 미실행.
