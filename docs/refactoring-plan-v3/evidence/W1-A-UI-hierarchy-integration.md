# W1-A / EX-049 — UI 위계·구성의 첫 통합
2026-12-31 · 기준 929f47f62329ddfd7c9ea3ad3bd0156f7f83c692 · F-002 부분 해결. **AUDIT_IN_PROGRESS / 전체 수직 수락 아님.**
## 경로·감사
기존 tree 12 blob: SKILL 1, references 5, examples 2, scripts 4. 이번 기존 본문 및 reference 5개 전문(visual-grammar, evidence, Korean, type-color, checklist)을 읽고 통합. 기존 examples/scripts와 shared existing-screen-edit 전문 및 로컬 설치는 다음 감사 범위. 다른 W1-A 대상 UX/DS는 개별 감사 미착수. 기존 description 및 사용자가 반려한 실제 레이아웃/계측/승인 경계, scripts를 보존.
- F-002: 단일 주 행동/회색/고정 스케일·여백 등 이전 규칙이 v2 시각 문법의 맥락별 위계와 실제 충돌. 본문/체크리스트/근거/타입의 규칙을 조건화하고 전문 판단 정본을 연결.
- F-UI-01: 기존 상품 예제의 #9CA3AF 정상 크기 메타가 흰 배경에서 2.539:1, SC 1.4.3 AA 미달. #64748B는 4.759:1. 단순 약화=접근성 예외 아님.
- F-UI-02: 비텍스트 경계의 3:1을 모든 장식 테두리에 적용한 일반화와 24px 예외 누락/단위 혼용. W3C 공식 설명 본문에서 조건 확인.
- F-UI-03: 한글/일본어 줄바꿈과 line-height 수치, 장문 폭의 일률 적용을 실제 과업/언어/글꼴·CSS 사양으로 조건화. 이전 사고 사례 보존.
## 원전/실물 증거
출처/접근 범위·관찰/해석·적용 예와 한계는 [hierarchy-and-composition.md](../../../biz-experts-skills/biz-ui-designer/references/hierarchy-and-composition.md) §5~7 참조. W3C WCAG 관련 5개 Understanding 본문, CSS Text §5.1/§5.5, GOV.UK HTML/가이드와 Carbon Data table 관련 본문 직접 접근. KLReq 개요만, Apple HIG 본문/IBM Grid 첫 URL 미접근. 제3자 실제 화면 픽셀·사용자 연구 미실행. 원전 자산 재복제 없음.
## E-W1-A-001 실제 실행
Playwright/Chromium 144.0.7559.96 / Python 3.13.5, 자체 합성 HTML. 환경 Playwright 기본 브라우저 없음 → 시스템 chromium 사용; file URL navigation 정책 제한으로 자체 문자열을 page.set_content로 렌더.
`CHROMIUM_PATH=/usr/bin/chromium python test_hierarchy_lab.py`
- 1440px / 768px / 390px / 320px: no page overflow; 3+3 items; keyboard/edit/confirm PASS; contrast 2.539/4.759.
- 의도적 저대비 실패 검출 및 교정 값 확인. 실제 생성된 1440px/320px screenshot을 직접 확인: 데스크톱 기준선·독립 카드·검토 그룹의 구조 관찰, 모바일 표의 열이 스크롤 뒤로 가는 한계/독립 카드 세로화 관찰. 화면의 전체 미감/접근성 및 사용자 속도 평가 미수행, 스크린샷은 로컬 일시 산출물이며 Git에는 재현 HTML/test 저장.
- 로컬 Git blob hash HTML ae340e4f1fe7dfb0a9ed464d90f4d27611333738, test 59e4fc50824377f047f7da936547917d3bc9a608. 실제 저장 blob 대조.
## 후속
남은 UI scripts/examples/shared 원문과 실행, UI 전반 전문 라이브러리(타입·시지각·색/재질·구성·인터페이스 유형·실제 고품질 사례), 실제 원전 작품 관찰과 독립 A/B/C 및 holdout, UX/DS 경계, 설치 검증. 신규 지식의 실제 효과를 이번 계산/합성 fixture로 수락하지 않는다.
