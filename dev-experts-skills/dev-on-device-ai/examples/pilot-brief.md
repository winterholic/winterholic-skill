# NEW-D02 — 개발용 검증 과제
OD-01~03: 모델/quant·기기·실험 manifest, 실제 생성/임베딩 및 품질 비교, 손상된 모의 번들 복구. 실제 CPU 합성 MLP FP32/INT8 추론 및 toy artifact 무결성 거부·활성 pointer 변경을 추가. 훈련된 모델·LLM/embedding 및 모바일 런타임 NOT_RUN.
동일 브리프·환경·시간/비용·목표를 고정하고 기존 전문가 조합(B), 신규 후보(C), 미사용(A)을 독립 비교한다. 실패 사례와 정상 대조를 포함한다. 원전의 검색 발췌는 실제 구현 성공의 증거가 아니다. 실제 테스트 기록에 version/device/artifact/log/observed/expected 및 NOT_RUN을 기입한다.

[W3-E 실행 사례](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md)는 OD-01/03의 제한적 계산/파일 계약만 확인. OD-02 실제 생성/임베딩 workload와 mobile backend·품질/메모리/열·서명/복구·독립 평가 미완료. 후보 비활성.
