# 스킬의 유형과 검증
2026-12-31 · [Agent Skills overview](https://agentskills.io/home) 공개 발췌 확인: progressive disclosure. 트리거와 실제 성과는 별개.
판단형은 전문 개념·원전·적용 조건·반례·선택의 tradeoff, 창작형은 실제 레퍼런스·시각 문법·산출물 대조, 실행형은 입력/출력·환경·실패·재현, 라우터는 책임·활성 후보·폴백. 혼합형은 필요한 층만 추가. 기존 유효한 절차를 분량 채우려고 중복하지 않는다.
예: 디자인 스킬은 실제 화면/의도·다른 방향을 제시, DB 스킬은 불변식·트랜잭션/쿼리 검증, 단순 변환기는 I/O 계약과 실패 fixture. 공통 frontmatter·파일 링크 검사와 실제 환경 설치/발동 구분.
고정 과업과 평가자 기준, no-skill/old/new 블라인드 비교, 실패/비용·holdout·공개 원본 라이선스. 작성자는 자기 결과를 성능 인증하지 않는다. 미검증 후보는 일반 라우팅에서 격리. 실제 모델 비교 미실행.

## v3 판단 — 실제 계약과 반례
[Agent Skills overview](https://agentskills.io/home): metadata discovery, SKILL.md activation, 필요한 bundle 로드의 분리. frontmatter가 유효해도 올바른 발동이나 목표 달성이 보장되지 않는다. 기존 전문 스킬 개정은 원전/적용 조건/반례/대안/실제 결과의 빈칸을 확인하고 유효한 기존 지식과 license 보존. 판단형과 실행형에 같은 분량 규칙을 강제하지 않는다. no-skill/old/new의 같은 과업 비교, 평가자 blind, 독립 holdout, 실패 심각도 및 시간·토큰 비용을 고정. static fixture 통과만으로 acceptance 금지. 실제 설치/모델 평가 NOT_RUN.
