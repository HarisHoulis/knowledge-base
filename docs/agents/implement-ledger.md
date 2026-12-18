# Implementer Findings Ledger

The append-only record of code-review findings on implemented tickets — the aggregation surface for evaluating implementer performance. One compact row per ticket. Full findings text lives in the originating ticket's issue comment and the code-review output, never here.

Roll rows into a dated archive (`.archive/` or a dated section) once the table passes ~50 rows.

## Severity rubric

| Severity | Threshold |
| --- | --- |
| **blocker** | A finding whose fix requires a decision the ticket didn't cover and the Pre-flight didn't list as an assumption (root-cause `unstated decision`); an out-of-bounds edit; a wrong-seam implementation; a missing requirement the ticket explicitly asked for. |
| **major** | A defect or scope creep that is objectively wrong against the ticket or spec, but fixable within the ticket's bounds and assumptions — a broken behavior, a bypassed seam, a missing-but-recoverable requirement. |
| **minor** | A judgement call: a Fowler smell, a disputed style point, or a partial requirement whose intent is ambiguous and was reasonably inferred. |

Every finding is graded blocker/major/minor; nothing is left ungraded.

## Categories

A finding's category is its review axis:

- **Spec types** — (a) missing/partial requirement, (b) scope creep, (c) wrong implementation, (d) bypassed seam / polluted layer, (e) temp mock left in prod, (f) hallucinated or tautological test, (g) architectural regression, (h) requirement drift, (i) unstated decision needed.
- **Standards (Fowler smells)** — Mysterious Name, Duplicated Code, Feature Envy, Data Clumps, Primitive Obsession, Repeated Switches, Shotgun Surgery, Divergent Change, Speculative Generality, Message Chains, Middle Man, Refused Bequest.

A documented-standard breach is a category of its own ("doc-standard") when no smell name fits.

## Root-cause taxonomy

Each finding is attributed to one class — the fix's root cause, not the surface symptom:

| Class | Meaning |
| --- | --- |
| **spec gap** | The ticket/spec didn't specify the behavior, so the implementer inferred it. |
| **seam gap** | The ticket didn't name a seam, or the implementer worked at the wrong one. |
| **bounding-box gap** | The ticket's bounds didn't contain the edit — the implementer touched something outside them. |
| **unstated decision** | The fix needs a decision the ticket didn't cover and the Pre-flight didn't list as an assumption. |

## Ledger

| # | Date | Signals | Categories | Severity | Root causes | Link |
| --- | --- | --- | --- | --- | --- | --- |
| 63 | 2026-08-23 | ✓ Preflight | ✓ seam | ✓ bounds | 3 asm | 0 esc | unstated-decision ×3, duplicated-code ×1, ambiguous-req ×1 | 5 minor / 0 major / 0 blocker | spec-gap ×2, seam-gap ×1, unstated-decision ×1 | [#179](https://github.com/HarisHoulis/knowledge-base/pull/179) |
| 170 | 2026-08-23 | ✓ Preflight | ✓ seam | ✓ bounds | 0 asm | 0 esc | spec-gap ×1, unstated-decision ×1, doc-standard ×1 | 3 minor / 0 major / 0 blocker | spec-gap ×2, unstated-decision ×1 | [#177](https://github.com/HarisHoulis/knowledge-base/pull/177) |
| 171 | 2026-08-23 | ✓ Preflight | ✓ seam | ✓ bounds | 0 asm | 0 esc | duplicated-code ×1 | 1 minor / 0 major / 0 blocker | spec-gap ×1 | [#171](https://github.com/HarisHoulis/knowledge-base/issues/171) |
| 172 | 2026-08-24 | ✓ Preflight | ✓ seam | ✓ bounds | 0 asm | 0 esc | duplicated-code ×2, requirement-drift ×1 | 3 minor / 0 major / 0 blocker | spec-gap ×3 | pending |
| 229 | 2026-09-03 | ✓ Preflight | ✓ seam | ✓ bounds | 3 asm | 0 esc | primitive-obsession ×1, spec-gap ×1, judgement-call ×1, unstated-decision ×1, requirement-drift ×1, tautological-test ×1 | 6 minor / 0 major / 0 blocker | unstated-decision ×2, bounding-box-gap ×3, spec-gap ×1 | [#243](https://github.com/HarisHoulis/knowledge-base/pull/243) |
| 249 | 2026-09-03 | ✓ Preflight | ✓ seam | ✓ bounds | 4 asm | 0 esc | overclaim ×2, analysis-tension ×1, table-clarity ×1, evidence-mismatch ×1, verification-gap ×1 | 6 minor / 0 major / 0 blocker | spec-gap ×3, bounding-box-gap ×1, unstated-decision ×1, seam-gap ×1 | [#249](https://github.com/HarisHoulis/knowledge-base/issues/249) |
| 254 | 2026-09-08 | ✓ Preflight | ✓ seam | ✓ bounds | 2 asm | 0 esc | duplicated-code ×1, tautological-test ×1, unstated-decision ×1 | 3 minor / 0 major / 0 blocker | spec-gap ×3 | pending |
| 262 | 2026-09-09 | ✓ Preflight | ✓ seam | ✓ bounds | 3 asm | 0 esc | doc-standard ×2, spec-gap ×1 | 3 minor / 0 major / 0 blocker | spec-gap ×3 | pending |
| 263 | 2026-09-11 | ✓ Preflight | ✓ seam | ✓ bounds | 4 asm | 1 esc | out-of-bounds ×2, assertion-shape ×1, trade-off-awareness ×1, duplicated-code ×2, data-clumps ×1, mysterious-name ×1, speculative-generality ×1, structural-decay ×1, scope-creep ×1, requirement-drift ×1, bypassed-seam ×1, unstated-decision ×1, tautological-test ×1, dead-branch ×1 | 11 minor / 2 major / 2 blocker | spec-gap ×7, unstated-decision ×4, bounding-box-gap ×2, seam-gap ×2 | [#268](https://github.com/HarisHoulis/knowledge-base/pull/268) |
| 302 | 2026-09-29 | ✓ Preflight | ✓ seam | ✓ bounds | 4 asm | 0 esc | message-chains ×1, duplicated-code ×2, primitive-obsession ×1, mysterious-name ×1, doc-standard ×2, requirement-partial ×2, scope-creep ×1, out-of-bounds ×1 | 8 minor / 2 major / 0 blocker | spec-gap ×4, unstated-decision ×3, seam-gap ×1, bounding-box-gap ×1 | [#332](https://github.com/HarisHoulis/knowledge-base/pull/332) |
| 655 | 2026-09-29 | ✓ Preflight | ✓ seam | ✓ bounds | 5 asm | 0 esc | duplicated-code ×1, assertion-shape ×1, seam-shape ×1, spec-gap ×2, seam-gap ×1 | 6 minor / 0 major / 0 blocker | spec-gap ×3, unstated-decision ×2, bounding-box-gap ×1 | [#657](https://github.com/HarisHoulis/knowledge-base/pull/657) |
| 656 | 2026-09-29 | ✓ Preflight | ✓ seam | ✓ bounds | 5 asm | 0 esc | baseline-drift ×1, assertion-shape ×1, duplicated-code ×1, trade-off-awareness ×1, scope-creep ×1 | 5 minor / 0 major / 0 blocker | spec-gap ×3, seam-gap ×1, bounding-box-gap ×1 | pending |
| 701 | 2026-10-07 | ✓ Preflight | ✓ seam | ✓ bounds | 4 asm | 0 esc | out-of-bounds ×1, scope-creep ×1, assertion-shape ×1, duplicated-code ×1, primitive-obsession ×1, test-placement ×1, requirement-drift ×1 | 6 minor / 0 major / 1 blocker | bounding-box-gap ×2, spec-gap ×3, unstated-decision ×1 | [#702](https://github.com/HarisHoulis/knowledge-base/pull/702) |
| 814 | 2026-12-16 | ✓ Preflight | ✓ seam | ✓ bounds | 3 asm | 0 esc | out-of-bounds ×1 (user-authorized) | 0 minor / 0 major / 1 blocker (user-authorized) | bounding-box-gap ×1 | [#815](https://github.com/HarisHoulis/knowledge-base/pull/815) |
| 806 | 2026-12-18 | ✓ Preflight | ✓ seam | ✓ bounds | 4 asm | 0 esc | assertion-shape ×1, optional-metadata-behavior ×1, duplicated-code ×1, requirement-drift ×1 | 4 minor / 0 major / 0 blocker | spec-gap ×3, bounding-box-gap ×1 | pending |
| 822 | 2026-12-18 | ✓ Preflight | ✓ seam | ✓ bounds | 3 asm | 0 esc | duplicated-code ×1, doc-standard ×1 | 2 minor / 0 major / 0 blocker | spec-gap ×2 | pending |
| 808 | 2026-12-18 | ✓ Preflight | ✓ seam | ✓ bounds | 5 asm | 0 esc | wrong-implementation ×1, assertion-shape ×1, duplicated-code ×1, doc-standard ×2, requirement-partial ×1 | 5 minor / 1 major / 0 blocker | spec-gap ×6 | pending |
| 809 | 2026-12-18 | ✓ Preflight | ✓ seam | ✓ bounds | 5 asm | 0 esc | assertion-shape ×1, bypassed-seam ×1, dead-code ×1, primitive-obsession ×1, test-weakening ×1, requirement-partial ×1 | 6 minor / 0 major / 0 blocker | spec-gap ×6 | pending |

**Signals** columns, per ticket: Pre-flight present (✓/✗), seam named (✓/✗), bounds stated (✓/✗), # assumptions, # escalations.
