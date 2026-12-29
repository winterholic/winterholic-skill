# 장치의 물리적 계약과 복구
[Raspberry Pi hardware](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)와 [Getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html)의 보드별 전원/저장/연결 사양을 확인. GPIO의 논리 수준·허용 전류·핀 역할과 센서 전원은 구체 부품 문서에서 확인하며 연결 전 전원 차단. 고전압/위험한 전기 부품은 자격 있는 전문가 영역. 전력 예산, USB 장치 부하, 발열과 throttling, 저장 쓰기량·내구성.
## 설계
센서 값의 단위·보정·노이즈·시간과 누락을 정의. 장치 offline에서 허용 동작, bounded buffer·중복 전달·시간 재동기화, 상태/기록 분리. 제어는 물리적 안전 상태와 사용자 수동 제어권이 우선이며 네트워크 정상 여부에 종속시키지 않는다. 장치 접근권한·업데이트·데이터 최소화.
## 검증
합성 센서 stream에서 누락/순서/단위, 정상 재부팅과 데이터 복원. 실제 보드와 허가된 테스트 환경에서 전원 안정·온도·장시간 작동·네트워크 재연결·백업 복원. 시뮬레이션만으로 전기적 안전/실제 장치 신뢰성 판단 금지.
