# ADR-0003 — Fork policy: upstream merges vs cherry-picked fixes

- **Status:** Proposed (owner decision pending)
- **Date:** 2026-12-10
- **Decider:** Owner
- **Supersedes:** None
- **Related:** `0001-foundation.md`, `../../REPOSITORY_COMPARISON.md`, `../../THIRD_PARTY_LICENSES.md`

## Context

Yomisenpai is a fork of MangaCrisp 0.7.1b0. The upstream project receives fixes, security patches, dependency updates, and feature work. The fork has diverged in branding, data directories, packaging, and M2 scope. A maintainer must choose how to handle future upstream changes: merge upstream generally, or stop merging and cherry-pick only targeted security fixes and dependency updates.

## Decision

**Recommendation:** Do not merge upstream automatically. Continue cherry-picking targeted security fixes and dependency updates into separate commits or pull requests, and review any broader upstream merge separately. The owner decides; this ADR is a decision record only and does not change application behavior.

## Why

**Merging upstream generally**

- Pros: tracks all upstream fixes and features at once; reduces repeated cherry-picking; keeps the fork closer to upstream for future rebase/merge; easier to inherit security and dependency fixes.
- Cons: brings upstream feature/API/UI changes that may conflict with Yomisenpai scope; can introduce regressions or branding/path changes; makes review and rollback harder; can drag in upstream license/asset changes; may require resolving many conflicts; the fork's M2 work may be overwritten or destabilized.

**Stopping and cherry-picking only**

- Pros: preserves Yomisenpai behavior and scope; keeps merges small and reviewable; allows a deliberate security/dependency update without unrelated feature churn; easier to explain and audit.
- Cons: repeated cherry-picking can drift from upstream and miss unrelated fixes; security/dependency patches may be incomplete or delayed; upstream feature work is not inherited; maintaining a patch series is ongoing overhead; conflicts can still occur when shared code changes.

**Recommendation:** Cherry-pick targeted security fixes and dependency updates by default. Review any broader upstream merge as a separate, owner-approved change with a full test/build pass. Do not automate merges. This keeps the fork stable while not ignoring security fixes.

## Consequences

- Preserve upstream history and tags; do not rewrite history, force-push, or merge upstream into the main line without owner approval.
- Cherry-picked fixes should be small, documented, and linked to upstream references where available.
- Dependency updates should be reviewed for license/build/security impact; LGPL/Qt/7-Zip obligations still apply.
- If the owner approves a broader merge, do it in a separate branch with a full test/build pass and a rollback plan; do not make it automatic.
- This ADR changes process, not application behavior. The existing full suite and build/smoke gates still apply.

## Verification

- ADR only; no code or behavior change.
- Full test suite and packaged smoke test still pass after this record.
- No new automatic update/network behavior is introduced.

## Follow-ups

- Owner decision on the fork policy.
- If a broader upstream merge is approved, record the merge commit and review scope here.
- Keep cherry-picked security/dependency fixes tracked in the release notes or a separate security-fix log.