---
type: "IDMC Lesson"
title: "Define each shared metric once and point every task at it"
description: "When the same metric (e.g."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-113"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Define each shared metric once and point every task at it

When the same metric (e.g. lifetime value) is computed separately by a CRM sync, a real-time process payload and an app API, the numbers drift apart. Define it once as a warehouse view with an explicit formula, and make every mapping task and consumer read it.

# Evidence

two sample records went from three different values to one value everywhere[^evidence]

[^evidence]: Field evidence
