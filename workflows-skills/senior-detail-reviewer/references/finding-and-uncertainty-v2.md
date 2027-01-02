# 리뷰 지적의 개별 판정
2026-12-31 · 기존 read-only 및 배치 판정·오탐 만장일치 규칙 유지.
finding의 원본 ID·revision·위치·실패 조건·영향·증거. 판정자에게 동일한 명확한 범위와 해당 코드/호출 경계 제공. 실제 재현, 코드에서 도출, 추정 구별. 주장에 대한 근거가 없으면 valid 확정이 아니라 사람 확인/보류; false positive를 확정하려면 주장된 조건이 불가능하거나 실제 계약상 허용된 근거. 두 판정자가 같은 잘못된 전제를 공유할 수 있으므로 만장일치만으로 사실이 성립하지 않는다.
예: index key 지적은 재정렬/상태 보존 조건이 존재하는지 확인. 정적 목록에서 결함 재현 조건이 없으면 오탐 또는 범위 밖 의견. 지적이 이미 수정됐으면 원래 revision의 판단과 현재 상태를 구분. 코드 수정/커밋 금지, 결과는 기존 보고서에 append.
합성 판정 fixture의 오탐/보류/유효 상태만 검증, 실제 다중 모델 판정 성능 미실행.

## v3 판단 — 실제 계약과 반례
finding의 identity는 이전 카드 번호뿐 아니라 revision/path/symbol/behavior 및 실패 조건. 코드 이동이나 수정 후 old line을 그대로 적용하지 않는다. 예: timeout 위험 finding은 최신 config·retry·downstream effect를 확인하고 동일 문제가 없으면 resolved-by-change, 근거 부족이면 unverified, 재현 시 confirmed로 구분. severity는 영향과 발생 조건, 회귀/권한/데이터 손실에 따라 판정하고 취향을 blocker로 승격하지 않는다. 독립 reviewer의 응답이 없거나 실제 코드를 읽지 않았다면 확인했다고 표시하지 않는다. 보고서 append와 기존 findings 기록 보존. 실제 agent reviewer 미실행.
