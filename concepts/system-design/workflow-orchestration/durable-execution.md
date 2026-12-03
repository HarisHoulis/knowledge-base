---
domain: system-design
subdomain: workflow-orchestration
concept: durable-execution
title: Workflows and Durable Execution: Beyond Request-Response
sources:
  - title: "Workflows and Durable Execution: Beyond Request-Response"
    url: "https://blog.bytebytego.com/p/workflows-and-durable-execution-beyond"
    author: "ByteByteGo"
    date: "2026-12-03"
---

# Workflows and Durable Execution: Beyond Request-Response

Most applications follow a request-response pattern where a client makes a request and a server returns a response quickly. But some processes have much longer lifetimes—generating a large export file, or onboarding a customer across several services—and must continue even after the original HTTP connection closes or the server restarts. The common approach is to accept the request, record the work durably, return an operation identifier (e.g., HTTP 202 Accepted with a status URL), and let the client poll for progress. This moves work into the background but introduces the responsibility of tracking what happens after the request ends, which is where workflows come in: a set of steps, decisions, and waiting conditions that take an operation toward an outcome, with each execution having its own identity, inputs, progress, and results.

A basic workflow can be built with just a cron job and a database table—a status column tracks progress between runs. But as the application grows, you need work claiming (atomic updates or ownership leases), retry bookkeeping (attempt counters, last error, next_attempt_at), operator-wait states, and transition history for visibility. These are core responsibilities of a workflow engine. State machines make progress explicit: instead of a vague PROCESSING label, each state has meaning and transitions have conditions, so updates must match an expected current state and stale messages can't corrupt a canceled operation. Still, a state machine only describes behavior—an execution system must store transitions, dispatch work, detect failures, and resume interrupted operations.

Durable execution preserves enough information outside the process so progress survives crashes. Workflow logic is separated from activities: the logic decides which steps to run, while activities do the actual work, and a platform maintains a durable event history of scheduled activities, results, timers, and messages. After a crash, another worker replays the workflow logic against recorded history to reconstruct state and continue from the unfinished step—without re-executing completed activities. This requires determinism: replaying the same history must produce compatible decisions, so external interactions (like fetching today's exchange rate) belong in activities with recorded results. Long-running executions also demand versioning strategies when code changes mid-flight.

Duplicates are a separate problem: if a payment charge succeeds but the worker crashes before reporting success, a retry could charge the customer again. Idempotency—sending the same idempotency key on every retry, enforced by the receiving service—makes repeated attempts safe. Recovery combines retries (for transient failures) with compensation (for undoing completed work), forming the saga pattern: separate local transactions with compensating actions when the overall operation can't proceed. Compensation follows business rules (refunds create new transactions, cancellations may incur fees) and lacks the isolation of a single database transaction, so intermediate results may be visible to other processes.

- Long-running processes should be accepted asynchronously (e.g., 202 Accepted with a status URL) and tracked as workflows with their own identity, inputs, progress, and results.
- A cron-plus-database workflow works for small cases but eventually needs work claiming, retry bookkeeping, operator-wait states, and transition history—core workflow engine responsibilities.
- Durable execution separates workflow logic from activities and uses a durable event history plus deterministic replay to resume after crashes without repeating completed activities.
- Idempotency keys, enforced by the receiving service, make retries safe when an external action succeeds but its result is never recorded.
- Sagas combine retries with compensating actions for partial completion, but compensation follows business rules and lacks the isolation of a single database transaction.