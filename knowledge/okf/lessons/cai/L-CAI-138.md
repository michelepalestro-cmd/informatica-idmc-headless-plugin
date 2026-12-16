---
type: "IDMC Lesson"
title: "Retries and replays lose hand-off headers: let the process ask the system of record for the decision"
description: "A parked message (waiting for an approval or for missing items) is republished with a hand-off header, for example approved=1, when it is released."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-138"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retries and replays lose hand-off headers: let the process ask the system of record for the decision

A parked message (waiting for an approval or for missing items) is republished with a hand-off header, for example approved=1, when it is released. An operator retry or a replay of the same message from an error queue arrives without that header, and a process that decides on the header parks it again. Have the process ask the approval or hold store for the message's current decision on every run: approved continues, rejected ends in a terminal state, pending parks.

# Evidence

an approved message was parked again on an error-queue retry; after the change its retry was delivered (2026-10-08)[^evidence]

[^evidence]: Field evidence
