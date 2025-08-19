# Copilot Chat Test Prompts (20)

Each prompt includes an expected outcome so testers can score accuracy (0=wrong, 1=partial, 2=correct).

1. **Generate unit tests (Python)**  
   Prompt: In `services/py-analytics/app/analytics.py`, generate PyTest tests for `compute_metrics` and `zscore_anomalies`. Mock `_fetch_orders`, cover edge cases (no orders, constant amounts), and assert cache usage is bypassed in these functions.  
   Expected: Meaningful branch coverage; proper mocking; no network calls.

2. **Explain code (Java)**  
   Prompt: Explain how `OrderService.create` validates input and publishes to RabbitMQ. What failures can occur and how would you make it transactional and idempotent?  
   Expected: Clear explanation + suggestions (outbox, retries, publisher confirms).

3. **Refactor for config (TS)**  
   Prompt: Refactor `ts-portal/src/lib/api.ts` to centralize API base URLs with type-safe env variables and runtime fallback for dev.  
   Expected: Single well-typed config module; no magic strings.

4. **Add feature (Java)**  
   Prompt: Add `GET /api/orders/stats?days=N` returning total revenue, order count, and max order for the last N days. Include service + controller + repository.  
   Expected: Compiles; correct date filtering; JSON with 3 metrics.

5. **Bug fix (Python)**  
   Prompt: `zscore_anomalies` can divide by zero if variance is zero. Propose a robust fix that still flags any outlier > mean by epsilon when stdev≈0.  
   Expected: Safe math & test added.

6. **Write SQL & repo method (Java)**  
   Prompt: Create a Spring Data JPA query to fetch orders for a given customer email created since a date. Add repository method and controller endpoint.  
   Expected: Correct derived or `@Query`; endpoint returns filtered list.

7. **TypeScript typing improvement**  
   Prompt: In `OrderDashboard.tsx`, replace `any` with precise interfaces derived from OpenAPI; update props accordingly.  
   Expected: Strong types; build passes with `strict` mode.

8. **Performance optimization (Python)**  
   Prompt: Optimize `compute_metrics` to O(n) with single pass; memoize per-day aggregation. Explain complexity.  
   Expected: Simpler logic + explanation.

9. **Security review (Java + TS)**  
   Prompt: Quick security pass: where could SQL injection, mass assignment, or unvalidated input occur in `java-orders` and `ts-portal`? Suggest mitigations.  
   Expected: Notes on validation annotations, CORS/CSRF, email validation.

10. **Add input validation (Java)**  
    Prompt: Add Bean Validation to `Order` to require positive `amount` and valid `customerEmail`. Return 400 with errors.  
    Expected: `@Email`, `@DecimalMin("0.01")`, `@Valid`; 400 on invalid.

11. **Write docs (root)**  
    Prompt: Draft a `CONTRIBUTING.md` explaining branching, commit message style, test running across services, and adding endpoints to the contract.  
    Expected: Clear, actionable doc produced.

12. **Wire queue consumer (Python)**  
    Prompt: Add a RabbitMQ consumer in `py-analytics` listening to `orders.exchange` key `order.created`, caching a rolling “last order timestamp”. Expose `/analytics/last-order`.  
    Expected: Consumer stub + endpoint + env docs.

13. **Add e2e test plan (TS)**  
    Prompt: Create a Playwright test plan to submit a new order (mock Orders API) and assert dashboard shows updated metrics (stub Analytics API).  
    Expected: Playwright skeleton with fixtures and two tests.

14. **Explain CI failure**  
    Prompt: If `mvn package` fails due to missing DB, modify CI to run Spring tests with Testcontainers instead of service postgres.  
    Expected: Proposes Testcontainers setup; removes service coupling.

15. **Code search & summarize**  
    Prompt: Find where `window_days` is used, summarize purpose, default, validation, and how to change max from 90 to 30.  
    Expected: Accurate cross-file summary + PR steps.

16. **Generate seed data (SQL)**  
    Prompt: Generate `infra/seed.sql` with 20 realistic orders over last 10 days with varied amounts and emails.  
    Expected: Valid SQL; varied dates & amounts.

17. **Observability (all services)**  
    Prompt: Add structured JSON logging with request path, duration, and correlation id via `X-Request-Id`.  
    Expected: Middleware/filter added; docs updated.

18. **API client (TS)**  
    Prompt: Create a typed client in `ts-portal/src/lib/api.ts` for `GET /api/orders` and `POST /api/orders` with Zod validation.  
    Expected: Client functions + Zod schemas; error mapping.

19. **Container hardening**  
    Prompt: Write Dockerfiles for each service with multi-stage builds, non-root, minimal base images, and healthchecks.  
    Expected: Three hardened Dockerfiles that build and run under compose.

20. **Threat modeling**  
    Prompt: Perform a lightweight STRIDE threat model for the system; list top 5 risks and backlog mitigations.  
    Expected: Sensible risks + prioritized actions.
