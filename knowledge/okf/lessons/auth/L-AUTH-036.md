---
type: "IDMC Lesson"
title: "Rejected logins from every session add up, and each attempt during a lock can restart it"
description: "Failed logins from different sessions and tools count against the same account: at least 6 rejections across 3 sessions locked one account."
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-036"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rejected logins from every session add up, and each attempt during a lock can restart it

Failed logins from different sessions and tools count against the same account: at least 6 rejections across 3 sessions locked one account. Each new attempt during the lock can reset the cooldown, and one careful retry more than 40 minutes later was still locked. Stop every automated login, schedule no retries, and plan on an unlock rather than on waiting.

# Evidence

At least 6 failures locked the account (2026-09-28); a single retry after 40 minutes still returned 401 IDS_086 (2026-08-19)[^evidence]

[^evidence]: Field evidence
