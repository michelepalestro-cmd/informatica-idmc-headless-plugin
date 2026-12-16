---
type: "IDMC Lesson"
title: "Metadata Command Center is REST-driven; INFACore is a client-side SDK with no server endpoint"
description: "INFACore is a pip-installable Python/CLI SDK that authenticates to IDMC and drives a Secure Agent."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-011"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Metadata Command Center is REST-driven; INFACore is a client-side SDK with no server endpoint

INFACore is a pip-installable Python/CLI SDK that authenticates to IDMC and drives a Secure Agent. It has no server-side endpoint, so a probe for an "INFACore service" 404s even when INFACore is usable; do not gate work on that 404. Drive catalog work through MCC's backing REST: catalog-source management plus the executable and observable routes.

# Evidence

MCC catalogsources GET 200 while INFACore probes 404[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-131](../cdgc/L-CDGC-131.md)
