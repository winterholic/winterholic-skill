# Next.js 원본과 중복 스킬의 분리

상태: UPSTREAM_AUDIT_STAGED / VERIFICATION_PENDING. 기존 SKILL.md와 upstream 원본 불변. 활성 연결 미실시.
기준 Git blob: 437896b40cc30d87f617661c4f12ba424d303fe4.

## 판단
upstream의 순수 문서와 래퍼의 메타데이터·추가 설명을 구분한다. sub-skills/next-best-practices와 동일 이름의 중복 참조 및 버전 차이는 활성 설치 경로로 확인한다.

## 대조 사례 (합성)
동일 기능을 설명하는 문서가 세 곳에 있더라도 세 개를 모두 로딩할 이유는 없다. 동일 blob이면 중복 내용임을 판정할 수 있다.

## 조건·제약
upstream 파일·디렉터리는 변경하지 않는다. 문서 해시만으로 배포 경로·라이선스·최신성은 증명되지 않는다.

## 검증 과제 (미실행)
blob 대조, 래퍼 diff, 원본 provenance와 실제 설치 매핑의 중복 검사.

출처: 기존 SKILL 분석 및 독자 합성. 원격 upstream, 라이선스 전문, 최신 공식 문서, 실제 런타임 및 독립 A/B/C 미검증.
