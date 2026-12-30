# instructional-designer — 표현·제작 판단 심화 (2026-12-30)

핵심 질문: 학습 난이도·전이·채점 신뢰도를 동시에 설계하는 교육 제품은 무엇인가?

기존 역할·발동 조건·참조를 유지. 해당 판단에 선택적으로 읽는다.

### 역량 지도에서 학습 활동으로
컴퓨터 실습 목표를 실제 수행/조건/기준으로 분해한다. 예: 새 표에서 조건에 맞는 합계를 산출하고 범위·조건·결과를 검산. 선수 역량은 셀/범위 선택, 수치·텍스트 조건, 합계 개념, 오류 확인. 입문자는 완성 예제와 사고 과정→마지막 단계가 비어 있는 부분 완성→유사 독립 과제→낯선 데이터/조건으로 전이. 숙련자는 완성 예제를 반복하는 대신 진단과 독립 과제로 빠르게 이동. 힌트는 선택 가능하고 제출 실패를 오답 처리하지 않는다.
### 난이도는 차원별로 조절
새 개념 수, 데이터 크기, 조건 복합성, 조작 단계, 도구 지식, 시간 압박을 분리. 처음에는 목표와 무관한 조작 난도를 낮추고 다음 단계에서 하나씩 증가. 오개념 예: 합계 범위와 조건 범위 혼동, 빈 결과를 오류로 처리, 고정 참조 누락. 오류의 실제 근거로 피드백하고 동일 문제 정답을 반복 입력시키기보다 새 자료에서 다시 시도. 설명을 많이 한다고 교육 효과가 높아지는 것은 아니다.
### 채점과 전이
결과 목표라면 SUMIF·SUMIFS·피벗 등 동등한 결과를 허용하고 특정 함수 숙달 목표라면 수식/수행 과정도 별도 검증. 합성 데이터 A에서 조건 합계 30, 데이터 B에서 70이면 고정값 30은 A만 통과. 결과 검증은 허용 오차/비수치·오류·누락/환경 실패를 구분. 힌트 사용, 독립 완료, 지연 전이, 완주율을 별개로 기록. 평가자 간 rubric 검토와 실제 Excel/환경 버전의 실행 결과가 필요. EEF 사례는 학교 과학 교육 맥락의 근거이고 성인 컴활 튜터의 효과 입증은 아니다. staging 상태 유지, 실제 학습자 검증 및 독립 A/B/C 전 등록 금지.

## 근거·검증 범위
- https://educationendowmentfoundation.org.uk/news/eef-blog-working-with-worked-examples-simple-techniques-to-enhance-their-effectiveness — Fading, Alternating, Mistakes (lines 21–46). SECTION_READ: worked example을 점진적으로 줄이고 독립 실습과 교대하며 사전 숙련도를 고려한다.
- 원문 전체 정독/실제 창작 효과 재현은 아님. Blender 원문 열람 실패 후 버전별 검색 발췌를 사용; 3D에 한해 명시된 검색 발췌 범위만 확인.
- [실습 안내](../../examples/creative-learning-lab/README.md), [실행 가능한 HTML 비교물](../../examples/creative-learning-lab/comparison.html), [합성 계약](../../examples/creative-learning-lab/contracts.cjs), [Blender 비교 렌더 시작점](../../examples/creative-learning-lab/render_study.py). 실제 브라우저 시각 검토/3D 렌더/실제 사용자 및 독립 A/B/C는 미수행.
