# Wave 15 — LIFE 건강·응급·학습·일·커뮤니케이션
2026-12-31 · 기준 f9b96fdee746e7fe29030b3414ca029d8b4316a8
- d4b7894: fitness, nutrition, sleep, mental-care, medical-navigation, emergency.
- ee11bab: productivity, learning, negotiation, career, writing, speaking, english.
- 이번: 실행 예제 및 검증 범위.
## 변경
13개 기존 SKILL frontmatter 보존 및 판단 reference 추가. 운동 목표별 부하 선택, 식단 질과 에너지 추정, 수면 기회·질·주간 기능과 약물, 정신건강 안전과 기능, 진료 경로·검사 해석, 응급 신고·현장 안전, 작업 용량, 학습 인출·전이·피드백, 협상 BATNA와 조건, 커리어 증거와 채용 퍼널, 글/발표의 장르, 실무 영어와 언어 학습. 기존 긴급 게이트와 전문 상담 경계를 보존하고 1339를 E-GEN/응급 출동과 혼동하는 표기를 수정. 실제 응급 처치·임상 판단보다 119 및 의료진 지시 우선.
## 근거
WHO 신체활동/건강한 식단, CDC About Sleep, 보건복지상담센터 109, 질병관리청 응급상황정보와 E-GEN, 2025 한국 심폐소생술 지침 게시·정오표(2026-02-09), IES 학습 가이드 웹 요약, Harvard PON BATNA 공개 웹 자료 확인. 신규 reference에 링크. 기존 ACSM/KDRI/수면학회·언어/생산성/발표 원전 전문과 기존 모든 수치·절차 재감사는 미수행. 최신 임상 지침 전문·실기 검증이나 개인별 의료 판단을 주장하지 않는다.
## 검증
[fixtures/wave15](fixtures/wave15/README.md): Python 7/7 실제 통과. 합성 산술·학습 예제·참고범위 표현 검증만 수행. 긴급 분기 예시의 임상 검증, 실제 건강 효과, 학습자 전이/협상/채용 성과, 실사용 사용자 평가, 독립 A/B/C, 설치 및 holdout 미실행.
## 상태
기존 BIZ 52/52, DEV 92/92, LIFE 25/38, 전체 169/254 초도 전문 지식 개정. 신규 12/12 구현 유지(수락 미완료). 남은 LIFE 13종: concierge, ceremony, cleaning-laundry, cooking, english-usage, interior-repair, japanese-usage, korean-usage, resell-secondhand, science, smart-buying, telecom-saving, travel. 외부 과학 원본·하네스 제외 경계 보존. 초도 개정은 최종 품질 인증과 구분.
