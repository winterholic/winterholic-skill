# 08-model-profiles — 모델 프로파일(모델 행동 특성)

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [_README](_README.md) — 모델 자체의 행동 특성(지시 준수 강도, 강조·절대 규칙 반응, 위임·트리거 성향, 조기 종료, 검증 지시 반응, effort)과 "이전 모델용 하네스 중 이 모델에서 불필요하거나 역효과로 공식 확인된 것"만 모은다. 런타임 기능은 [../09-runtime-profiles/_README.md](../09-runtime-profiles/_README.md), 사용자 하네스 판단은 hub와 결
- [claude-fable-5-2](claude-fable-5-2.md) — 지시를 가깝게 따르고 never를 절대로 읽으며 누적 주의 문구에 멈춘다. 이전 모델용 하네스 7종이 공식 지목됨 키워드: Fable 5.2, never 규칙, 승인 너무 많이 물음, 과위임, 모델 바꿨다
- [claude-haiku-5-5](claude-haiku-5-5.md) — low·medium에서 검증 없이 완료 보고. 공식 권고는 검증 문단 추가로 큰 모델과 반대 방향 키워드: Haiku, 작은 모델, 서브에이전트 실행자, 검증 없이 완료, 조기 종료
- [claude-opus-sonnet-5-6](claude-opus-sonnet-5-6.md) — Opus 5.6은 경고를 규칙처럼 받고 많이 읽는다. Sonnet 5.6은 형식 지시를 매우 가깝게 따르고 사용자 압박에 규칙을 놓는다 키워드: Opus 5.6, Sonnet 5.6, 5.5에서 옮김, 형식 규칙 과적용, effort 기본값
- [google-gemini-models](google-gemini-models.md) — 샘플링 파라미터를 경고 없이 무시. 다른 행동 축은 근거 부족 키워드: Gemini 4, Carbon, Argon 폐기, temperature 무시
- [openai-gpt-models](openai-gpt-models.md) — 상충 규칙이 누락보다 불안정. 한 묶음씩 빼고 같은 eval 재실행, 절대어는 불변식에만 키워드: GPT-6.3, GPT-5.6, OpenAI 마이그레이션, ALWAYS/NEVER, 프롬프트 줄이기
