# Wave 12 — AI·데이터·CS·도구
2026-12-31 · 기준 27e6efdd28e6c56eeed60f6e0632a5ae52d1f075
- 6634c17: data-analysis, ml-basics, computer-vision, media-ffmpeg, math-stats, llm-engineering, algorithms, cs-fundamentals.
- 69f4e9b: git-advanced, regex, data-viz, geo-maps, tech-writing, opensource-license, hardware, windows-powershell.
- 이번: 실행 fixture 및 실제 검증 범위 정정.
## 보강
16개 SKILL frontmatter 보존 및 판단 reference 연결. grain/누출/임계값, 영상 좌표와 시간, 불확실성, 모델·RAG 평가 범위, 알고리즘 불변식, OS 자원, Git 작업 격리, 문자열 의미, 시각화, CRS, 문서 과업, 라이선스 조항, 하드웨어 호환성, PowerShell native process.
## 근거
pandas merge, scikit-learn pitfalls, NIST AI 600-1, Git bisect/worktree, Vega-Lite encoding/scale, RFC 7946, Diátaxis, Microsoft PowerShell parsing/automatic variables 공개 검색 결과 확인. OpenCV/FFmpeg는 공식 원전 후보 링크만 확인 대상으로 기록(전문 미검증). 기존 책·라이선스·하드웨어·정규식 원전은 유지하되 재열람을 주장하지 않음. 전체 기존 reference/script 감사 및 버전 라벨 갱신 미실행.
## 검증
[fixtures/wave12](fixtures/wave12/README.md) 실제 9/9 unittest 통과. pandas, sklearn, OpenCV, FFmpeg/ffprobe, pyproj, Python, 임시 Git repo 사용. 200 seeded 알고리즘 대조, 일부 오류 대조. 모델 평가는 합성 train-only scaler/불균형 예시, LLM 증거 ID 판정은 toy predicate. 실모델/장치/실제 데이터·사용자 연구/PowerShell/라이선스 감사/독립 A/B/C·holdout·설치 검증 NOT_RUN.
## 상태
기존 BIZ 52/52, DEV 79/92, 전체 131/254 초도 개정. 신규 12/12 구현 유지(수락 미완료). 남은 DEV 13개: payments, notification, web-security, auth, cryptography, privacy-compliance, dependency-security, web-scraping, bot-building, seo-analytics, realtime, iot-raspberry, chief-architect. 보안은 방어·권한·안전한 자체 검증 중심. 최종 품질 인증과 구분.
