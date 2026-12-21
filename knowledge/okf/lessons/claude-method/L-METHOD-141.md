---
type: "IDMC Lesson"
title: "A filled-in credential template stayed inside a shareable KB for days because each session only noted it"
description: "A login template file in the KB was filled with a real username and password."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-141"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A filled-in credential template stayed inside a shareable KB for days because each session only noted it

A login template file in the KB was filled with a real username and password. The KB's own share gate flagged it, and at least three sessions over several days reported it as 'not mine, needs your decision' and moved on. A secret in a share-bound artefact is a stop-the-line item: blank the values (keep the template), tell the owner to rotate the password, add the file to the ignore list, and put it as the first line of the report rather than a footnote.

# Evidence

Flagged 10-29, 11-01 and 11-02; empty template confirmed on 11-10 before publishing[^evidence]

[^evidence]: Field evidence
