# Wave 3 — 신규 BIZ 전문 후보 4종
2026-12-31 · 기준 0d883a0ee6d3ae1a045556ca10d225d8031109d0
- NEW-B02~05: 각각 SKILL.md, 2개 전문 reference, 합성 pilot brief 구현. 상태 IMPLEMENTED_UNVALIDATED, 활성 라우터 미수정. NEW-B01 유지.
- 기존 product-designer, motion-designer, content-marketing, life-learning 책임 경계만 보강(전문 리팩토링 완료로 세지 않음). 기존 frontmatter 유지.
- 출처: AAAI MDA 초록, Xbox Accessibility Guideline 108, Blender Studio Storyboard 및 Project Gold, EBU R128 공식 페이지, CMU Eberly, CAST UDL, IES WWC의 검색 결과/발췌 확인. 전문·원본 영상/음원 직접 재생 미수행. 실제 사례의 저작물 복제 없음.
## 실행 확인
동일 JS verify 함수와 JSON fixture를 커밋 전 실행: gameReachability=PASS, gameRecovery=PASS, videoContiguous=PASS, videoDuration=PASS, soundStateSeparation=PASS, educationOracle=PASS, educationHardcodeRejected=PASS, rubricTotal=PASS. 의도적으로 손상된 fixture의 복귀 경로/컷 연속성/사운드 의미/합계/루브릭 오류 5개 검출. 저장소 재현: node docs/refactoring-plan-v2/fixtures/wave3/check.mjs. 실행한 것은 동일 함수와 데이터의 인메모리 검사이며 저장된 Node 파일 자체 실행은 미수행.
## 미검증
실제 greybox/플레이·영상 편집/렌더·실제 오디오/청취·스프레드시트 파일/재계산·학습자/전문가 평가, 설치본·라우팅 실행, 기존 참조 전체 감사, A/B/C/holdout NOT_RUN. 합성 fixture 정합성을 전문 성능으로 간주하지 않는다. 신규 5종 전부 후보 구현 상태, 채택은 별도 수락 게이트. 다음 묶음은 신규 DEV 6종 및 출시 감사 후보(기존 계획 14~15 기준).
