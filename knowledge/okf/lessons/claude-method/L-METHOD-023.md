---
type: "IDMC Lesson"
title: "Four evidence states are never merged: WORKS, DOC, REJECTED, UNTESTED"
description: "WORKS = a live status code observed on a stated org and date (\"proven as of <date>\")."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-023"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Four evidence states are never merged: WORKS, DOC, REJECTED, UNTESTED

WORKS = a live status code observed on a stated org and date ("proven as of <date>"). DOC = a named Informatica guide states it but nobody exercised it ("documented, unproven"; never report it as working). REJECTED = refused with a code (`405` = read-only at any permission level). UNTESTED = absent from all evidence: unknown, not unsupported. A blank or `--` cell means untested, not absent; `405` means absent. List every verified verb per endpoint and keep `untested: PUT, PATCH` apart from `rejected: PUT 405`. Never upgrade DOC to WORKS without a live response.

# Evidence

569 of 830 endpoint-verb combinations were untested in the July corpus; earlier wrong calls traced to merging untested with rejected[^evidence]

[^evidence]: Field evidence
