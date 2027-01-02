# W7-04 DEV security, client and payment reconciliation
2027-01-03 KST · inspected revision 4546c68a51695fa0326fd1d4e8de48d07621ece4.
## Scope
19 DEV SKILL.md bodies retrieved, selected decision passages inspected and corrected; 10 corresponding specialist judgment references supplemented. Not a full bundle audit. No excluded or preserved skill altered.
## Corrections
- Auth: RFC 9700 public-client refresh token protection; rotation or sender constraints, JWT revocation and state verification, bcrypt bytes, HttpOnly limits.
- Crypto: Argon2id/scrypt vs legacy bcrypt, nonce per-key uniqueness and limits, trusted digest vs MAC vs signature/identity; Fernet authenticated encryption terminology.
- Web security: context-specific sanitation, credential transport, SameSite vs origin, CORS not authorization or CSRF substitute.
- Payments: logical operation identity distinct from order ID, repeated independent partial refunds, provider key retention/version, authoritative event/query, timeout remains unknown; no new transaction merely because lookup is empty.
- Dependencies: no blanket delay for urgent exploited patches; scanner coverage/freshness; library/consumer lockfile contract.
- Privacy and notifications: purpose and actual processing boundary, open tracking uncertainty, unique intent is not external exactly-once.
- React: StrictMode root scope and lifecycle, compiler coverage and memo not correctness, event handling not business idempotence.
- Next: distinct Cache Components and previous model, route segment option incompatibility, server action authorization and invalidation, version-pinned migration.
- JS/TS: agent scope, best-effort vs durable work, type assertions and diagnostic suppression limits.
- Vue: synchronous cleanup registration, stale results and actual request cancellation distinction.
- CSS: unprefixed base applies across widths; semantic token identity not repetition count.
- Browser extension: session vs durable storage, synchronous listener registration and initialization, concurrency.
- Electron: exact origin/frame/window and capability checks, no raw IPC bridge.
- Realtime: connection is not replay; gap recovery and delta vs snapshot, sequence scope.
- SEO: live vs indexed view and diagnostic delay; CSR not categorically unindexable.
- Flutter/RN: actual isolate/JS/native cost, decoding assumptions, row identity and memory scope.
## Sources retrieved this pass
RFC 9700 https://www.rfc-editor.org/rfc/rfc9700.html ; OWASP password storage https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html ; Stripe https://docs.stripe.com/api/idempotent_requests and https://docs.stripe.com/webhooks ; Next https://nextjs.org/docs/app/guides/migrating-to-cache-components and https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config ; React https://react.dev/reference/react/StrictMode ; Vue https://vuejs.org/api/reactivity-core.html ; Chrome https://developer.chrome.com/docs/extensions/reference/api/storage and https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle ; Electron https://www.electronjs.org/docs/latest/tutorial/security/ ; MDN https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises. Selected relevant sections/excerpts only; not a comprehensive version or legal audit.
## Actual development execution
Node v22.16.0, node --test test_contracts.mjs, 7 passed, 0 failed/skipped, TAP duration 396.0425 ms. Executed file Git blob SHA 9bffa18fb74156fd4fd2dfa3f1ec59a3cb5a8188. Re-run from repository root: node --test docs/refactoring-plan-v3/pilots/w7-client-contracts/test_contracts.mjs.
1. Promise.all rejects while the sibling later completes.
2. Deferred promises: previous query result arrives late and generation guard rejects it.
3. Synthetic additive stream: gap blocks cursor, replay and duplicate handling restore total 112.
4. Actual URL parser: exact origin vs unsafe string prefix comparison with reserved test domains.
5. Actual UTF-8 byte count: 25 Korean characters occupy 75 bytes; no bcrypt library invoked.
6. Actual Node WebCrypto AES-GCM roundtrip and rejection of mismatched AAD; one generated key and nonce only, no key lifecycle certification.
7. Synthetic in-memory payment identity map: two equal-amount independent refunds distinct; same operation duplicate; changed amount conflict. Not persistent ledger or provider test.
## Limits and state
19 rows remain AUDIT_IN_PROGRESS, no acceptance. No live payment, IdP, web framework or browser extension/Electron runtime, mobile device, WebSocket/SSE deployment, external vulnerability test, legal evaluation, or independent A/B/C/holdout performed. Existing third-party and historical assertions not comprehensively reverified. W7 DEV cumulative selected reconciliation 43/92, with 49 remaining in this pass type; all 43 still require full bundle and effect closure. 
