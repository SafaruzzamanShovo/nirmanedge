---
name: production-deployment
description: Prepare NirmanEdge release readiness, isolated deployment rehearsal and rollback reviews without granting production access.
---

# Production Deployment

1. Read docs/DEPLOYMENT.md and identify revision, target, database, media storage and rollback owner. If authorization or target is unclear, limit work to a plan. Never purchase resources or touch the existing site during rehearsal.
2. Verify pinned dependencies, production settings and secret presence without printing values. Run tests and deployment checks against isolated settings. Review migration plan for locks, data loss and backward compatibility.
3. Verify a restorable backup in isolation. Exercise static collection, migrations and startup on the authorized test target with outbound delivery disabled. Check host handling, HTTPS, assets, draft isolation and a synthetic submission.
4. Rehearse the prior release against a compatible schema. Stop on failed recovery, exposure or persistent errors. Record revision, timings, findings and outstanding approvals in docs/QA_REPORT.md. Never overwrite newer data during rollback.
