# Wave 16 — LIFE 초도 개정 마무리
2026-12-31 · 기준 245c540e0796a37e54ef9ba29aaffc8dbabb87ad
- 553a6f1: korean-usage, japanese-usage, english-usage, cooking, cleaning-laundry, interior-repair.
- a1dbfd7: ceremony, smart-buying, travel, telecom-saving, resell-secondhand.
- 이번: science, concierge 및 실행 예제.
## 전문 판단
13개 SKILL frontmatter 보존, 신규 판단 reference 연결. 규범/허용/문체·경어 관계·영어 용법, 조리 열/안전·세제 혼합 금지·집수리 안전, 경조사 관계/상조 계약, 구매 수명 비용, 여행 시간/안전, 통신 실제 총비용, 중고 상태/거래, 과학 보고와 연구 타당성, 긴급 행동과 라우팅 구분. 기존 로컬 과학 원본 및 하네스 제외 경계 유지.
## 출처
국립국어원 제47항/질의, USDA 남은 음식 보관, CDC 표백제/소독, 외교부 해외안전여행/여권 안내, 스마트초이스 요금제 찾기, EQUATOR 보고 가이드 공개 웹 결과 확인. 기존 일본어/영어 판본·국내 식품/섬유·법령·약관 등은 앵커 유지, 전문 전수 재검증 미실행. 실제 요청 시 최신 공식 조건 확인 필요.
## 검증
[fixtures/wave16](fixtures/wave16/README.md): Python 6/6 실제 통과, 38개 카탈로그와 8개 합성 expected routing 구조 4/4 정상·4/4 결함 검출(JS 인메모리). 실제 어법 독립 평가·생활 실험·연구·의료·응급·설치·모델 A/B/C 미검증. 원본 과학 팩은 수정/공개하지 않았다.
## 상태
BIZ 52/52, DEV 92/92, LIFE 38/38, 전체 182/254 초도 전문 지식 개정. 신규 12/12 구현(수락 미완료). 남은 72개: STOCK 22, 글로벌 20(하네스 제외), 워크플로우 5, 서브 11, 외부 원본/adapter 14. 외부 원본은 직접 개작 대신 라이선스·갱신·adapter 검토로 처리. 초도 개정은 실제 전문성 향상 및 최종 품질 인증과 구분.
