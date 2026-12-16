---
type: "IDMC Lesson"
title: "Separate query parameters in a REST action URL with `&amp;`: a single-escaped `&` publishes, then fails at run time"
description: "The `url` of a `restSimpleBinding` is evaluated as an XQuery template, so after XML parsing it must contain `&amp;` between query parameters: write `&amp;amp;` in the connector XML."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-145"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Separate query parameters in a REST action URL with `&amp;`: a single-escaped `&` publishes, then fails at run time

The `url` of a `restSimpleBinding` is evaluated as an XQuery template, so after XML parsing it must contain `&amp;` between query parameters: write `&amp;amp;` in the connector XML. With `&amp;` in the file (a plain `&` after parsing) the connector imports and publishes, but every call fails before it is sent, with only 'An error occurred when executing the expression' in the agent's catalina log; a catch with a default output around the Service step hides it completely (here a dependency check silently answered 'not blocked'). The trap starts with the second query parameter. [L-CAI-023](../cai/L-CAI-023.md) found the same double escaping in a form-encoded body.

# Evidence

a 4-parameter GET never reached its server until the URL was double-escaped; afterwards it answered and the process used the result (2026-10-09)[^evidence]

[^evidence]: Field evidence
