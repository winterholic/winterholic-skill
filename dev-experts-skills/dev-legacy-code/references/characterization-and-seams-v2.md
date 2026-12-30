# 레거시의 동작을 이해하고 안전하게 바꾼다
2026-12-31 · 전문 판단
기존 Feathers 원전 앵커 유지(전문 미재열람). Fowler [Refactoring Boundary](https://martinfowler.com/bliki/RefactoringBoundary.html) 검색 발췌의 관찰 행동 개념을 적용.
## 현재 행동과 요구
characterization은 실제 행동의 기록이지 의도/법적·보안적 정당성의 선언이 아니다. 알려진 결함·민감 데이터 노출·부적절 동작은 유지해야 할 계약과 분리. 호출부, 실제 입력 분포, side effect 및 숨은 의존/설정/시간·업무 예외 확인. fixture에 실제 민감 정보를 복제하지 않는다.
## seam과 이행
시간/네트워크/저장소의 좁은 seam, wrapper/adapter, dependency injection, branch by abstraction. 신규 동작을 별도로 검증하고 shadow 비교는 읽기/부수효과 없는 조건에서만. 구/신 데이터/버전 호환·실패 시 롤백과 정합성, 단일 권위. 재작성은 비용/기회비용·도메인 학습·이행 가능성이 정당화할 때 선택.
## 검증
기존/신규의 정상·경계·오류 및 업무 결과 대조. 문서와 관측의 불일치는 가설로 조사. 삭제하려는 guard의 실제 이유/사용 조건 확인. wave10 작은 함수 대조는 실제 legacy migration이나 운영 회복 증명 아님.
