---
type: "IDMC Lesson"
title: "One canonical lease format, and a reaper that understands exactly that format"
description: "Mixing claim schemes (a `wip:` label, a `claimed:` label, and a LEASE label with a JSON comment where a later `released:true` block supersedes it) caused double claims, and a reaper written for one format left crashed l…"
tags: ["claude-method", "overturned"]
x-idmc-id: "L-METHOD-064"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One canonical lease format, and a reaper that understands exactly that format

Mixing claim schemes (a `wip:` label, a `claimed:` label, and a LEASE label with a JSON comment where a later `released:true` block supersedes it) caused double claims, and a reaper written for one format left crashed leases stale forever and once reaped a live one. Pick one canonical tool and format; reap by the tracker's own `updated_at` (heartbeat labels get clobbered by concurrent label PATCHes); sweep orphans (a lease label with no active lease comment) separately; re-assert terminal states after a reaper race; and ship the reaper and validate-sweep crons with the deploy script so they cannot drift to retired scripts.

# Evidence

Stale leases reaped correctly after the fix; a reaper pointing at a retired script had been reaping nothing[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-100](../claude-method/L-METHOD-100.md)
