# xlsx — 전문 작업 판단 심화

2026-12-30. 기존 발동·범위·라이선스와 사용자 작업 보존 계약 유지. 로컬 companion이며 원본 SKILL.md를 변경하지 않음. 런타임 연결/출처 provenance 확인 대기.

### 데이터와 수식 계약
row grain, 고유키, 단위, 기간, 누락/0/문자열, 입력·계산·출력의 역할을 먼저 정의한다. 합성 값 [10, 빈값, 0]의 합은 10, 관측 숫자 평균은 5이며 빈값을 0으로 대체하면 평균 10/3이 된다. 중복 행·필터·기간·환율이 합계에 미치는 영향을 명시한다.
### 편집과 재계산
수식의 존재, 상대/절대 참조, 교차시트·이름 범위, 수식 캐시, 실제 재계산 결과를 분리한다. 수식 생성 라이브러리가 수식 값을 계산한다고 가정하지 않는다. 입력 변경 시 참조 범위와 합계, 0분모/결측/잘못된 날짜, Excel 에러의 처리 및 차트를 확인. 기존 파일은 매크로·외부 링크·표·조건부서식·검증을 보존하고 임의 실행하지 않는다.
### 실습
합성 입력/계산 시트를 생성하는 스크립트와 숫자 검산 제공. 구조 및 formula 문자열 검사는 실제 Excel 재계산/시각 검사와 다름. 실제 xlsx 생성/재계산·차트 렌더 및 독립 평가 미실행. 원본 라이선스/런타임 연결 검증 대기.

## 근거 및 검증 범위
https://learn.microsoft.com/office/open-xml/spreadsheet/working-with-formulas — EXCERPT: 수식 텍스트와 캐시 값, 읽는 애플리케이션의 계산 책임. 이번 회차 공개 검색 발췌만 확인. 전문 검토 아님.
[실습 안내](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/README.md), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/contracts.cjs). 실물 렌더·대상 앱/버전 실행 및 독립 A/B/C는 미검증.
