---
type: "IDMC Lesson"
title: "The -mdm host is live even when one prefix 404s: a 403 with an errorId beside a bogus 404 is a role gap"
description: "On one pod, `/business-360/*` returned 404 and the host was declared unmounted."
tags: ["mdm", "overturned", "403", "404"]
x-idmc-id: "L-MDM-010"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The -mdm host is live even when one prefix 404s: a 403 with an errorId beside a bogus 404 is a role gap

On one pod, `/business-360/*` returned 404 and the host was declared unmounted. DNS resolved and `/business-entity/public/api/v1/entity/<be>/search` returned 403 "Authorization Client Error" with an errorId while a bogus sibling returned `404 CMN00005`: the route exists and the caller lacks a role. A host verdict needs more than one prefix. Supersedes [L-MDM-064](../mdm/L-MDM-064.md).

# Evidence

403 errorId versus bogus 404 CMN00005 (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-064](../mdm/L-MDM-064.md)
