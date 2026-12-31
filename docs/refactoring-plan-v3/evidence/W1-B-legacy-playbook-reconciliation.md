# W1-B / legacy playbook 정합화 (2026-12-31)
base f2ce23c7340ead33939b00f165d4e139665a86fa. 기존 product-design-process, spec-templates, prd-templates 전문 확인 및 본문 잔여 일반화 정리.
- 제품: 고정 저충실도 순서, 5명/85% 보장으로 읽히는 규칙, outcome 단일 평가를 맥락화. 기존 Cagan/Design Council/JTBD·실제 회고·핸드오프는 유지; 전체 저서/실물 효과 재확인 아님.
- 서비스: IA 확정 우선·데이터 4상태 강제, 미정 보관의 무기한 기본값, 취소/환불 자동 완료의 잘못된 함의를 수정. 결제/장바구니 정책은 합성으로 표시. 사용자 권리·보존/청구 계약 미정이면 실제 정책을 확정하지 않음.
- PRD: 기존 예제 가상 8,000/40%/92→95%가 실제 로그처럼 쓰인 문서와 timeout→자동 재승인 사례를 새 합성 문서로 교정. 결과 미확정, 확정 실패, 승인 응답 유실, 보상 미확정 구분. 실제 결제/PG 호출 없음. Stripe 관련 공식 본문, Cucumber Given/When/Then, GOV.UK 지표 관련 절과 연결.
- 기존 decision_receipt.py 및 spec_lint.py 전문 조회. 발견: 동일 만기일 다수의 sorted(due) tuple dict 비교 TypeError 가능, 손상 행이 있어도 due exit=0, 일반 표와 영수증 표를 구별하지 않음. spec_lint는 단어 탐지이므로 품질 판정 아님. 스크립트 실행/교정은 미실행, 후속 회귀 범위에 기록한다.
- 별도 evidence 문서들의 잔여 5명/고정 단계/권한·PR/FAQ 일반론도 추가 정리 필요. 전체 스킬 G1~G7 미수락. Fieldnote의 24 합성 조합은 이전 commit의 실제 실행 증거로만 참조. 새로운 런타임 시험을 수행한 것이 아님.
