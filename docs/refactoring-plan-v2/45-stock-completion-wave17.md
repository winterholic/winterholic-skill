# Wave 17 — STOCK 초도 개정 마무리
2026-12-31 · 기준 2bd6ff100daea204a3ecb357ebc1641aaa423584
- 5b26945: deepvalue, quality, garp, growth, special-situations, dividend, trend, swing, momentum-runner, intraday, pattern-theory.
- 8aeede4: factor-quant, statarb, execution, ml-alt-data, macro, sector-rotation, portfolio-risk, tail-risk, behavioral, chief-strategist, scorecard.
- 이번: 실행 예제 및 진행 기록.
## 변경
22개 기존 SKILL frontmatter 보존, 학파별 판단 reference 추가. 장부/실현가, 증분 ROIC, PEG 분모, 내포 성장, 조건부 이벤트, 배당 지속성과 총수익, 봉 확정·갭·미체결, 패턴 반증, 팩터 정의와 비용, AR(1) 반감기 적용 조건 및 무차원 z-score/금액 비교 교정, IS와 잔여 수량, label 시간 중첩, 발표 빈티지, 상대수익과 자금 흐름 구분, 집중과 상관 스트레스, 헤지 지급·carry, 기저율과 편향, CIO 독립 근거, Brier 사건과 미채점 처리. 학파 규칙의 절대화·손익 보장 표현 일부 교정. 기존 공통 evidence-source-contract와 private overlay/원장 경계 유지.
## 근거
공개 웹 발췌: Damodaran Growth/Terminal Value, Kenneth French Data Library, FRED/ALFRED real-time periods, CFA Institute Backtesting & Simulation, SEC Investor.gov order types/execution. 기존 Graham/Buffett/Lynch/Fisher/Weiss/Greenblatt/기술 학파/통계차익/거시/행동/헤지/Tetlock 등 원전 앵커 유지, 전문 재열람 미수행. 현재 기업·시장 데이터 및 한국 거래소 규정 검증 미실행. 신규 reference의 출처 링크는 기존 87개 reference 감사 완료를 의미하지 않는다.
## 검증
[fixtures/wave17](fixtures/wave17/README.md): 실제 Python 11/11 통과. 전부 합성 입력이며 산술/경계/시점의 선택된 사례만 증명. 실제 가격·공시 빈티지·시장 replay·생존편향 제거 전체 백테스트·기존 스크립트 전수·실거래·독립 모델 A/B/C·holdout 미실행. 개인 전략 오버레이 및 계좌/운영 시스템 변경 없음.
## 상태
BIZ 52/52, DEV 92/92, LIFE 38/38, STOCK 22/22, 전체 204/254 초도 전문 판단 개정. 신규 12/12 구현(수락 미완료). 남은 50: 글로벌 20(하네스 제외), 워크플로우 5, 서브 11, 외부 원본/adapter 14. 외부 원본은 직접 개작하지 않고 라이선스·갱신·adapter 검토. 초도 개정은 실제 전문성 향상 및 최종 품질 인증과 구분.
