# 워크로드별 용량·장치와 실측
CPU/GPU 이름이나 메모리 용량 하나로 제품을 결정하지 않는다. workload matrix: 동시 작업/입력 규모/연산량/메모리 bandwidth와 capacity/저장 I/O/네트워크/열·전력/소음/확장·예산. 장비의 지원 API·런타임·OS·드라이버/폼팩터/전원·냉각 확인. 제품 스펙은 최신 공식 원문, 공개 benchmark는 정확한 모델/전력/쿨링/메모리 설정과 반복/테스트 조건 확인.
| 작업 | 주요 판단 | 반례 |
|---|---|---|
| 로컬 LLM | 실제 weight/KV/temp memory, bandwidth·backend/quant 지원 | RAM 용량만 충분해도 latency/지원 연산에서 실패 |
| 영상/3D | codec 지원, GPU memory/compute/fill, CPU decode·I/O | 고속 GPU라도 source decode/업로드 병목 |
| 빌드/테스트 | CPU thread scaling, 메모리, 작은 파일 I/O | 코어 두 배가 빌드 두 배를 보장하지 않음 |
| 상시 서버 | idle/peak power, 복구, 저장장치 내구/백업, 네트워크 | 높은 peak 성능과 낮은 총소유비가 일치하지 않을 수 있음 |
공유 메모리와 전용 VRAM은 구조/지원이 다르다. 시스템 메모리 일부가 GPU에 사용 가능한 환경은 OS/앱 몫과 peak를 따로 계산. 모델 파일 크기와 실제 프로세스 RSS, VRAM, 물리 memory를 중복 합산하지 않는다. 벤치 결과는 실제 workload의 품질/비용·온도·실패와 비교. [Core ML performance report](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode): 장치별 compute/time/placement 측정 사례. 모델 추론 자세한 분석은 on-device-ai 후보의 고유 책임. 사용자의 실제 장비 측정 없이 구매 효과 보장 금지.
