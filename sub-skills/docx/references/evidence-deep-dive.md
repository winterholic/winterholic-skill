# docx — 전문 작업 판단 심화

2026-12-30. 기존 발동·범위·라이선스와 사용자 작업 보존 계약 유지. 로컬 companion이며 원본 SKILL.md를 변경하지 않음. 런타임 연결/출처 provenance 확인 대기.

### 텍스트 편집과 구조 편집
기존 문서의 제목 스타일, 섹션/페이지 구분, 표·목록·필드, 관계·머리말·꼬리말, 주석/변경 추적, 이미지 앵커를 조사한다. 동일 문장이 여러 run에 걸쳐 저장될 수 있어 단순 XML 문자열 교체로 모든 사례를 해결할 수 없다. 전체 문단 재작성은 필요한 서식과 필드를 잃을 수 있으므로 실제 변경 범위를 좁힌다. 제목을 굵은 평문으로 바꾸면 시각 유사성에도 탐색과 목차가 손상될 수 있다.
### 실습 및 검사
합성 문서: 한글 제목·목록·표·링크·페이지 넘김·머리말. 수정 전후의 의미 구조·변경 대상/비대상 텍스트·관계·편집 가능성·렌더를 비교. 페이지 수는 글꼴·여백·줄바꿈·렌더러에 따라 달라지므로 구조 검증과 레이아웃 검증을 분리한다. 필요한 글꼴의 사용 권한과 실제 대상 Word 환경을 확인한다.
### 한계
Open XML 문서 구조 안내는 Word 호환이나 페이지 결과 보장이 아니다. 아래 생성 스크립트는 합성 원본을 만드는 출발점으로 미실행; 실제 docx 편집/렌더/호환 검증 없이 완료로 세지 않는다. 원본 보존 및 외부 링크/매크로 자동 실행 금지.

## 근거 및 검증 범위
https://learn.microsoft.com/en-us/office/open-xml/word/structure-of-a-wordprocessingml-document — EXCERPT: WordprocessingML 문서·본문·문단·run의 구조. 이번 회차 공개 검색 발췌만 확인. 전문 검토 아님.
[실습 안내](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/README.md), [합성 계약](../../../docs/refactoring-plan-v2/staging/examples/sub-skill-studio-lab/contracts.cjs). 실물 렌더·대상 앱/버전 실행 및 독립 A/B/C는 미검증.
