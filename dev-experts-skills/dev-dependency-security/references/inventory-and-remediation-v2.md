# 의존성의 실물과 보안 대응
2026-12-31 · 전문 판단
CISA SBOM 공식 자료 [SBOM](https://www.cisa.gov/sbom) 원전 후보; 검색 결과의 공개 설명은 SBOM을 구성요소 inventory로 다룬다. 전문 재확인 대기.
## inventory
직접/전이 의존, 실제 버전·빌드 artifact·환경/플랫폼·배포 위치, lockfile와 최종 결과의 차이. SBOM은 구성 요소 가시성 도구이며 완전성/취약 여부 보증은 아니다. 라이선스/유지보수/출처/업데이트 정책을 함께 확인. 불필요한 의존 제거와 표준 기능 후보.
## 대응
공식 공급자 권고/영향 버전·실제 설치/사용 여부·업무 중요도·수정 버전·완화/업그레이드 호환성. 검증된 패치 적용 후 빌드, 정상 기능·회귀, artifact/배포 revision 대조. 미검증 영향은 단정하지 않으며 조치 owner·기한·검증·예외 근거 기록. 외부 대상 공격 재현 없이 자체 inventory와 공식 권고로 방어 판단.
## 검증
합성 dependency inventory에서 누락/버전 불일치와 patch 상태를 확인. 실제 취약점 스캐닝·공급망 감사/외부 시스템 점검 미실행.

## v3 판단 — 적용 조건과 실패 반례
lockfile이 있어도 OS 패키지·vendored 코드·선택 플랫폼 의존·빌드 도구·동봉 binary가 실제 artifact에 포함될 수 있다. source inventory와 artifact SBOM을 비교하고 버전·digest·provenance·지원 상태를 연결. CVE severity만으로 실제 도달 가능성이나 긴급도를 확정하지 않되, 근거 없는 not affected도 금지. 패치·격리·대체·기한부 예외의 owner와 재검토 날짜를 명시하고 회귀를 실행. 긴급 보안 수정은 일률적 출시 유예보다 위험 평가를 우선. 실제 공급망 스캔/배포는 별도.
