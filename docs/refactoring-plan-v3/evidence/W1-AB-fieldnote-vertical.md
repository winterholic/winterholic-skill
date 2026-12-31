# W1-A/B / E-W1-AB-007 — 제품·정책·PRD·디렉팅 통합
2026-12-31 / base 4f82a6ee2dadd561b10431a2211dd3df96623fb8. 부분 수직 연구와 구현. 수락 없음.
## 기존 파일 감사 범위
Git recursive tree untruncated: W1-B 18개 blob(제품 5, 서비스 5, PRD 4, 창작 4). 4개 SKILL과 4개 v2/창작 방향 reference(추가 창작 critique, example) 전문 조회; 기존 product-design-process/evidence, spec-templates/evidence, prd-templates/evidence는 제목·판정/규칙 추출 열람. 기존 decision_receipt.py, spec_lint.py 및 기타 공용/원전 전문·실행 미완료. W1-A는 기존 회귀 작업 지속 필요.
발견: product 본문의 저충실도/전환 중심 일반화, service IA 확정·예외 중심의 충돌, PRD 결제 응답 유실을 실패로 단정한 수용기준, 후보 creative의 원전 사례/실물 부족. 각각 본문·새 전문 reference 반영. 기존 template의 유사 모순과 예시 가상 수치의 정리 후속. trigger/하네스/설치 설정 변경 없음; creative candidate 비활성 유지.
## 원전
Design Council Framework, Basecamp Write the Pitch, GOV.UK prototype, Standard 2/3, completion rate 및 usability benchmarking, Cucumber Gherkin, Stripe advanced error handling, Pentagram Platform/15, Disney Visual Development, Cooper Hewitt Pixar exhibition. 관련 공개 본문/설명 직접 접근; 외부 작품 픽셀/원전 저서 전체/실사용자 미관측. 적용 및 한계 각 reference 참조.
## 실행
Python Playwright Chromium, container /mnt/data/wskill-w1b. `python test_fieldnote.py` -> 24/24 browser scenarios PASS: 4 widths x 2 directions x 3 response modes; no duplicate simulated records; keyboard and width checks. HTML hash d4e1ecc6410ae60e688590b2841c6584e9bc02f3, test b00db1b35b64ab76cfcc71b3f11e23e66ca08e80; 저장 blob 동일성 대조. 자체 craft-1440 screenshot 직접 관찰. 24개는 같은 좁은 합성 동작의 조합이며 실제 사용성/미감/서버/비동기 시간/권한 및 전체 접근성 검증 아님. 원전 작품 및 independent A/B/C, 설치/라우팅/holdout 미실행.
원장 7대상: 기존 6개 AUDIT_IN_PROGRESS 유지, creative는 CANDIDATE 상태 유지하면서 evidence 연결. 신규 후보 자동 등록 없음.
