# W0-A / F-001 — 딥밸류 산식 오류 교정 영수증
2026-12-31 · 기준 HEAD db0cc8c2a3ed2eb3683cc40c1786fefb78b1c46a · EX-220. **부분 오류 교정, 전체 스킬 수락 아님.**

## 감사
Git recursive tree(3093 entries, truncated=false) 기준 해당 스킬 기존 8개 blob: SKILL, 6 reference(asset-recovery, evidence/master, financial-forensics, Graham, valuation-methods, value-realization), 계산기. 전부 조회했으며 계산 계약과 근접 내용을 감사했다. shared/실제 로컬 설치본 및 원전 전수 확인 미완료.
F-001은 문서 예시뿐 아니라 netnet_screen의 기존 `mos(threshold,market_cap)` 반환 키 '청산 안전마진%'에도 재현되는 계산 의미 오류. NCAV proxy와 cutoff 대비 할인 및 회수 추정액을 분리. 0/음수/비유한 가치에서 MOS 계산 불가. strict cutoff 동일값은 미통과. 출력 키 변경을 SKILL에 명시; GitHub 검색 3개 쿼리(청산 안전마진, netnet_screen, deepvalue_calc.py) 반환 0건이라 외부 소비자가 없다고 증명할 수 없음. 로컬 사용자/다른 repo 소비자 확인 필요.
보존: 기존 description, 학파·가치 실현 게이트, NNWC 및 Graham Number 식, 공통 라우팅·하네스. 후속 감사 발견: 기존 실증 수익률 및 저자 직접 귀속·F-score 통계 원문 미확인, 장기 반복 스크린을 자동 강등하는 규칙의 과잉 일반화, valuation-methods의 FCFF/FCFE/기업/지분가치 명칭 혼용, 회수율/우선주/소수주주/부채 중복 가능성. W4-A에서 원전·전체 계약·실물 및 실제 평가 수행.

## 실행 증거 E-W0-A-001
Python 3.13.5, 격리 로컬 작업 디렉터리, 합성 계산. `python test_deepvalue_calc.py`: Ran 6 tests in 0.002s / OK. 최초 테스트의 Graham Number 기대 소수점 오기 0.00144 차이 발견; 독립 제곱값 192375000 기준으로 변경 후 재실행. `python deepvalue_calc.py`: NCAV=1200, cutoff=800, net-net=False, proxy MOS=33.3%, cutoff=0%, recovery=None; NNWC=450; Graham Number=13870원. 해당 파일 git hash-object: 계산기 3f14e86494e9938e8d87bdfe14487ba0b54da226, 테스트 6b13707317a231da43c992fffe6649067fa093f6. 저장소 blob과 대조 예정/반영 후 재조회. 실제 수익/시장 데이터/모델 A/B/C/설치 미검증. G1 전체·G2~G7 미수락. 원장 AUDIT_IN_PROGRESS 유지, F-001 국소 회귀 통과만 인정.
