# W1-A / composition scene study
2026-12-31, baseline e39760d069d579bbfb6e55550761610b6436a37a. UI/DS/UX AUDIT_IN_PROGRESS 유지.
## 조사
Carbon Typography 관련 본문(2026-09-29 갱신), Atlassian Color/Elevation 관련 본문, W3C contrast 설명 열람. 원전 직접 작품 픽셀/실제 사용자 관찰 아님. 조사와 독자 해석은 신규 UI/DS 문서에서 구분. 기존 UX heuristics-playbook 일부와 DS ds-playbook 부분 감사에서 고정 표본/지연·undo·테마 계층 일반화를 발견해 해당 규칙을 통합. 기존 스킬 설명/하네스 및 설치 설정 변경 없음.
## E-W1-A-004 실행
Python Playwright Chromium 144.0.7559.96, 자체 HTML. 처음 128 전체 조합 실행은 120s 제한으로 종료, EPIPE 출력; 완료 처리 금지. 독립 16 표본 재실행: 320/390/768/1440, 각 width별 서로 다른 brand/mode/density, 4장면. 결과: 16 scene x viewport x brand x mode x density combinations PASS; min sampled text/button contrast 8.016; modal keyboard/focus + studio reset PASS. document width, 선택 장면, page errors도 확인. 로컬 git hash-object: HTML 627c64b567fdc59eff9b1500b0fceb3f7964f252, test 689a93dabd9362b4fc1e89bbfadd65a6b8889b55; Git blob 대조 완료. 1440px 네 장면의 합성 screenshot 직접 관찰. 독립 시각 평가·실제 사용자·전체 접근성·전체 조합·실기기 미검증. 재현 스크립트와 자체 HTML을 커밋, 임시 screenshot은 저장소에 중복 반입하지 않음.
## 추가 확인된 도구 결함 (미수정, 재현 예정)
UI viewport_budget: parse_items에서 음수/NaN/inf 입력과 음수 count를 수용, viewport=0이 falsy로 처리되어 기기 기본값으로 대체. ui_probe: ratio()가 소수 2자리로 반올림한 다음 threshold 비교(4.499가 4.5로 통과할 위험); 상대 휘도 sRGB 분기 기준 구버전; 반투명 foreground/ancestor opacity를 배경과 합성하지 않고 산출 가능, inlineException은 휴리스틱이라 확정 판정 불가. 위 코드를 읽어 발견; 해당 원본 browser/self-test 및 전체 Python 실제 재실행은 아직 하지 않음. 다음 작업에서 실제 negative control과 함께 교정. UI probe fixture/old examples/shared, DS lint 및 전체 UX/DS 원전 감사도 남음. 로컬에서 GitHub raw DNS 해석 불가로 직접 clone/전체 런타임 감사 미수행.
