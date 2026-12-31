# 13 — 보존 대상 23개 경로별 독립 검토
v2 원본 보존은 품질·법적 권리 수락이 아니다. [source review](../skill-adapters-v2/source-review.json), [adapter 정본](../skill-adapters-v2/README.md), v2 26의 개별 입력을 읽고 아래 각 경로별 증거를 남긴다. 실제 upstream URL/commit·LICENSE 전문·NOTICE·bundled assets 및 dependency·허용 범위, 로컬 tree pin과 diff, 설치 경로, 현재 기술 버전, 중복·권리·실제 사용 검증을 공통 적용. 명칭이 같다는 이유로 동일 원본/권리를 가정하지 않는다. 보존 대상을 원본 덮어쓰기/공개 재배포/자동 설치하지 않는다. 권리 미확정은 BLOCKED_RIGHTS, 실행 환경 미확정은 BLOCKED_RUNTIME; 필요한 경우 독립 작성 지식과 적법한 공식 자료 사용. 아래 적용 과제는 기존 파일 내용을 무단 실행하는 지시가 아니라 권리가 확인된 환경 또는 독립 adapter의 검증이다.

| ID / 경로(SKILL.md 생략) | 개별 확인 및 실제 검증 |
|---|---|
| EX-145 imported-sub-skills/brainstorming | 출처/버전 및 로컬 수정 구분; 탐색/설계/확정 단계의 실제 대화·과잉 강제 여부, 현재 BIZ/기획과 책임 경계 |
| EX-146 imported-sub-skills/gemini-agents-api | API 제품군/서비스/SDK/인증/지원 버전 구분, 공식 샘플의 적법한 모의 호출 및 오류/비용/권한 계약 |
| EX-147 imported-sub-skills/gemini-api | 모델/SDK/endpoint/입출력 및 도구 지원의 최신성, 실제 지원 API와 독립 adapter의 샘플 계약 |
| EX-148 imported-sub-skills/gemini-interactions-api | interaction state/stream/취소/재개/데이터 처리의 지원 범위, 기존 API와 중복·혼동 방지 |
| EX-149 imported-sub-skills/next-cache-components | 로컬 adapter 및 공식 원본의 차이, Cache Components 지원 설정/버전, 실제 Next 앱 캐시/갱신 |
| EX-150 imported-sub-skills/next-cache-components/upstream | 원본 path·revision·license·tree pin을 별개 검증, adapter만 필요한 경우 원본 자동 발견 방지; 자체 Next fixture로 계약 비교 |
| EX-151 imported-sub-skills/nextjs | 로컬 적용 지침의 RSC/SSR/route/cache/version 범위, dev-nextjs와 상충 정리, 실제 prod build |
| EX-152 imported-sub-skills/nextjs/upstream | 정확한 upstream pin/라이선스·번들 hash, EX-246과 SKILL blob 일치 여부 및 전체 tree 차이 확인; 이중 설치 금지 |
| EX-153 imported-sub-skills/pr-review | 현재 자작/동명 review와 출처·책임 차이, 정상/결함 diff에서 지적의 실제 영향·오탐 |
| EX-154 imported-sub-skills/self-review | 작성자 자기 검토 vs 독립 검토 구분, 증거/오류 검출과 과잉 절차 검증 |
| EX-155 imported-sub-skills/session-distill | 원저작 및 영감 출처 구분, 기존 handoff/압축과 역할, 실제 fresh-context 이어가기와 의미 손실 |
| EX-156 imported-sub-skills/shadcn | 원본/CLI/component registry 권리·버전과 project-owned code 구분; 독립 앱의 component 조립·키보드·테마·실제 build |
| EX-157 imported-sub-skills/supabase-postgres-best-practices | MIT 표기/원본 revision·개별 번들 및 실제 지원 PG/Supabase 조건, 자체 DB 실행계획·권한/격리·운영 계약 |
| EX-158 imported-sub-skills/turbopack | 공식 origin/지원 Next 버전·build/dev 차이·fallback; 자체 앱의 build/diagnostics/호환 |
| EX-240 sub-skills/animate | 원본 확인 전 권리 미확정; 독립 모션 지식에서 실제 타이밍/중단/감각/접근성 비교 |
| EX-241 sub-skills/canvas-design | 원본/폰트/템플릿/자산 권리 개별 확인, 독자 canvas 결과의 조형/타입·실제 render |
| EX-244 sub-skills/docx | proprietary 제한 확인; 원본 신규 복제·설치·개작·배포 금지 유지. 독립 적법한 도구로 표/스타일/페이지/편집성 검사 |
| EX-245 sub-skills/frontend-design | 선언된 LICENSE 부재 해소 전 보류; 독립 UI 스킬과 실제 화면/미감/기능 비교, 자동 발견 제외 |
| EX-246 sub-skills/next-best-practices | EX-152와 SKILL blob 및 번들 전체 차이/권리 비교, 동일 지침 중복 로드 방지; 자체 Next 앱에서 검증 |
| EX-247 sub-skills/pdf | proprietary 제한 확인·원본 신규 사용/배포 보류; 독립 적법한 도구의 실제 PDF 레이아웃/텍스트 추출/권리 검사 |
| EX-248 sub-skills/pptx | proprietary 제한 확인·원본 신규 사용/배포 보류; 독립 도구의 편집성·슬라이드 실제 렌더 및 텍스트 오버플로 검사 |
| EX-249 sub-skills/vercel-react-best-practices | MIT 및 원본 tag/commit, React/Next 버전별 적용·실제 profiling, dev-react와 충돌/중복 |
| EX-250 sub-skills/xlsx | proprietary 제한 확인·원본 신규 사용/배포 보류; 독립 도구의 실제 workbook·수식/재계산·차트/읽기 검증 |

## 검토 종료
각 경로별 audit/provenance/rights/compatibility/installation/disposition 기록. 원본 보존 자체는 RETAINED_ACCEPTED가 아니다. 실제 권리·지원 버전/호환·설치 격리와 독립 가이드의 품질에 충분한 근거가 있을 때만 수락. 권리 미확정 상태에서 public history 삭제/강제 push·라이선스 변경·새로운 배포·설치는 별도 소유자 판단. 새 작업에서 기존 원본의 텍스트/자산을 재복제하지 않는다.
