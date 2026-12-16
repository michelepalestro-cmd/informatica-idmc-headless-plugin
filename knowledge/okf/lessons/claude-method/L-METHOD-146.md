---
type: "IDMC Lesson"
title: "A handoff prompt for someone else's org must match their stack and carry the lessons the task implies: the user corrected one draft three times"
description: "A how-to prompt for a colleague's Claude session went through three user corrections."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-146"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A handoff prompt for someone else's org must match their stack and carry the lessons the task implies: the user corrected one draft three times

A how-to prompt for a colleague's Claude session went through three user corrections. (1) 'Don't mention our own app, this is for a new org': all our names, ids, hosts and board keys had to go. (2) 'They don't have a VM or ClickHouse': the steps had to fit their actual source and target (flat file to Oracle) and their toolkit's limits (the generator had no Oracle target template, so: learn it from one exemplar mapping, [L-METHOD-129](../claude-method/L-METHOD-129.md)). (3) 'This doesn't include the address lessons': their mapping was named for address verification, so the proven verification lessons had to go in as a gated Part 2. Checklist before sending: generic names only, the recipient's connectors and runtime, the generator's known gaps, and the domain lessons, with a stop point.

# Evidence

Three rewrites in about 25 minutes; final prompt = Part 1 (trim to Oracle) + Part 2 (address verification, do not build until told) (2026-11-03)[^evidence]

[^evidence]: Field evidence
