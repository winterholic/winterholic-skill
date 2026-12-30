# ux-writer — 표현·제작 판단 심화 (2026-12-30)

핵심 질문: 서비스가 실제로 아는 상태와 사용자가 해야 할 일을 정확하게 전달하려면?

기존 역할·발동 조건·참조를 유지. 해당 판단에 선택적으로 읽는다.

### 상태별 언어는 정본과 연결
결제 요청을 보냈으나 결과 미확인인 PENDING, 서버가 확정한 SUCCEEDED, 명시적으로 실패한 FAILED를 구분. PENDING에 “실패했어요. 다시 결제하세요”는 중복 결제 위험. 성공이 확인되지 않았으면 성공 문구 금지. 저장 실패에는 작성 내용이 남았는지 확인된 경우만 보존을 약속. 오류의 해결 가능성·행동·영향·사용자가 통제할 수 없는 원인을 분리한다.
### 텍스트 설계와 실제 예시
입력 비어 있음: “이메일 주소를 입력하세요.” 형식 오류: “이메일 주소에 @와 도메인을 포함해 주세요.” 계정 상태 문제: “이 계정으로는 팀에 참여할 수 없어요. 팀 관리자에게 문의해 주세요.” 단, 관리자 문의가 실제 가능한 경우만. 서버 장애: “지금은 저장할 수 없어요.” 보존 여부에 따라 다음 행동 달리 제시. 빈 화면은 아직 생성하지 않음, 필터 결과 없음, 권한 없음, 로딩/오류를 구분하고 실제 가능한 CTA만 제공한다. 금융·삭제는 위험 범위/되돌릴 수 있는지를 정확히 명시. 감성 제품의 성공 화면은 언어의 온기를 유지할 수 있다.
### 콘텐츠 시스템
state→message ID→title/body/action/assistive announcement→policy/feature proof. 버튼은 의미 있는 단독 label, 오류는 label/hint와 연결, 상태 변화는 필요한 경우 적절한 live region, 중복 낭독 방지. 한국어 조사·높임말·어휘·날짜/숫자·복수형 현지화와 문장 잘림을 실제 화면에서 확인. 에러 하나마다 장문의 설명을 붙이지 않으며 정보가 필요한 상황에서 억지로 한 줄로 줄이지 않는다. 실제 HTML의 사례와 fixture는 상태 계약을 보여줄 뿐 보조기술/사용자 검증을 대체하지 않는다.

## 근거·검증 범위
- https://design-system.service.gov.uk/components/error-message/ — Validation guidance (line 59), recent changes (lines 408–411). SECTION_READ: 입력 검증 오류의 원인과 해결 방법을 설명하며 입력 보존 및 서비스 자체 문제와의 구분을 명시한다.
- 원문 전체 정독/실제 창작 효과 재현은 아님. Blender 원문 열람 실패 후 버전별 검색 발췌를 사용; 3D에 한해 명시된 검색 발췌 범위만 확인.
- [실습 안내](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/README.md), [실행 가능한 HTML 비교물](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/comparison.html), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/contracts.cjs), [Blender 비교 렌더 시작점](../../../docs/refactoring-plan-v2/staging/examples/creative-learning-lab/render_study.py). 실제 브라우저 시각 검토/3D 렌더/실제 사용자 및 독립 A/B/C는 미수행.
