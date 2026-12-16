---
type: "IDMC Lesson"
title: "The full PEM with literal \\n escapes works for CDI and every other consumer"
description: "After it fixed CDI plus the Data Gateway on one pod, the escaped-PEM form was prescribed for every org."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-035.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The full PEM with literal \n escapes works for CDI and every other consumer

After it fixed CDI plus the Data Gateway on one pod, the escaped-PEM form was prescribed for every org. On another pod the CDI connector rejected it while DBMI needed the PEM form. Was believed 2026-09-24 to 2026-09-28; overturned by [L-CONN-035](../connections/L-CONN-035.md).

# Evidence

'Invalid PKCS#8 data' from CDI on the second pod (2026-09-28)[^evidence]

[^evidence]: Field evidence
