---
type: "IDMC Lesson"
title: "When the same prompt reaches several sessions, find the others and split first"
description: "Several sessions often receive the same instruction or bug list."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-061"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When the same prompt reaches several sessions, find the others and split first

Several sessions often receive the same instruction or bug list. Before starting, search other sessions' recent transcripts or tracker comments for the same prompt, agree over SendMessage on one lead and a split by component (one session per system), and post leases on the board. A bug list sent to three sessions split cleanly into CAI steps, a database trigger and the app; a migration prompt resent to several sessions converged on one lead. Before messaging a peer, check its permission mode: a session in a prompting mode holds every incoming cross-session message for the user's approval (each one costs the user a click, many expire undelivered, and about 15 in one clean-up interrupted the user), so message only peers that receive directly, post one tracker comment on the issue the others read, and never resend a denied or expired message. Settle on one coordinator before anyone writes (two crossed splits caused most of the traffic), send the lane rules to every session that joins later, and before coding a fix assigned to you read the tracker comments and the deploy undo list: a peer may already have shipped an interim version, so rebase on the live file ([L-METHOD-071](../claude-method/L-METHOD-071.md)).

# Evidence

The lockout and the duplicate-import risk happened before the split, not after it; messages held, denied and expired in one day; two interim fixes found before a duplicate deploy; an md5 guard stopped one overwrite of a live fix (2026-10-01)[^evidence]

[^evidence]: Field evidence
