# 경계·데이터 — 서버/클라 설계·직렬화·Server Action (SKILL.md 비중복)

## 경계 설계 패턴

```
app/stocks/[code]/page.tsx          (RSC - fetch, 비밀 OK, 훅 불가)
└─ <StockHeader name= .../>          (RSC - 표시만)
└─ <CandleChart data={...}/>         ('use client' - 차트 라이브러리/상호작용)
└─ <WatchButton code= .../>          ('use client' - 클릭 핸들러)
```

- 서버→client props는 React Flight의 serializable type 범위. JSON과 동일하지 않으며 Server Functions/렌더된 요소 등 지원 타입도 있다. 일반 closure/임의 class instance는 불가. 클라이언트의 HTTP 요청도 유효.
- 클라이언트 컴포넌트가 서버 컴포넌트를 **children으로 받는 것은 가능** — "client 안에 RSC 못 넣는다"가 아니라 "client가 RSC를 임포트 못 한다"가 정확한 규칙. 레이아웃 셸(client) + 콘텐츠(RSC) 합성이 이 원리.
- `server-only` / `client-only` 패키지: DB 모듈 맨 위에 `import "server-only"` — 클라이언트 체인에 섞이면 빌드 에러로 조기 검출(안티패턴 2의 기계화).

## 직렬화 규칙 (RSC → client props)

| 타입 | 처리 |
|---|---|
| string/number/boolean/null·배열·평면 객체 | 그대로 |
| Date | Flight에서 지원. API/업무 계약상 ISO를 선택할 수도 있으며 locale/timezone hydration은 별도 |
| Decimal·BigInt | BigInt는 Flight 지원, 임의 Decimal class는 보통 지원하지 않으므로 명시 DTO. JSON/금액 표현은 별도 계약 |
| 함수·핸들러 | 일반 함수 전달 불가; 명시된 Server Functions는 지원. 일반 client handler는 client에서 정의 |
| 거대 데이터 | RSC payload/전송량 및 클라이언트에서 읽을 수 있는 데이터 증가 — 필요한 만큼만 가공해 전달(limit 규약) |

## Server Action 표준형

```tsx
// app/actions.ts
"use server";
import { z } from "zod";

const Input = z.object({ code: z.string().regex(/^\d{6}$/) });

export async function addWatch(raw: unknown) {
  const user = await requireUser();              // 1. 인증 - Action도 공개 엔드포인트
  const { code } = Input.parse(raw);             // 2. 검증 - 폼을 믿지 않는다
  await db.watchlist.add(user.id, code);         // 3. 작업
  revalidatePath("/watchlist");                  // 4. 캐시 갱신 - 이게 빠지면 "됐는데 안 보임"
}
```

- `useActionState`(클라)로 pending·에러 상태 연결 — 수제 loading state 불필요.
- Action에서 redirect는 try/catch **밖**에서 (redirect는 throw로 구현돼 있어 catch에 잡히면 안 됨 — 단골 함정).

## route handler가 정당한 경우

1. 외부 소비자(웹훅 수신·모바일 앱·타 서비스) — 계약은 dev-rest-api-design
2. 스트리밍·파일 응답 등 컴포넌트 모델 밖 응답
3. 서드파티가 요구하는 콜백 URL (OAuth redirect 등)

초기 서버 읽기는 직접 데이터 접근 후보. 브라우저의 재조회/실시간/다운로드 등의 자체 API 소비도 정당하다.

## 라우팅 구조 활용 요점

- `loading.tsx` = 그 세그먼트의 Suspense 폴백 — 필요한 async 경계와 fallback·prefetch/streaming 동작을 UX에 맞게 결정.
- `error.tsx` = 세그먼트 에러 바운더리('use client' 필수) — 페이지 전체 백지 방지.
- 병렬 fetch: 한 페이지에서 fetch 2개를 await 연쇄하지 말고 `Promise.all` — RSC에서도 워터폴은 워터폴.
- `generateStaticParams` = 알려진 경로 사전 생성(구 getStaticPaths) — 종목 상위 N개 사전 렌더 같은 용도.

## v3 적용 경계
위 Action 예시는 축약본. requireUser 외 대상별 권한 및 업무 validation/constraint, 중복/실패, 성공 후 invalidation, 안전한 오류 반환을 실제로 검증. server-only는 의존성 오용을 잡는 도구이며 반환 DTO/로그/HTML/RSC payload의 데이터 최소화와 인가를 대신하지 않는다.
