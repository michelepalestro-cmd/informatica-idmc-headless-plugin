---
type: "IDMC Lesson"
title: "CDGC DQ rule template import: allowed values and the Output Port Name question"
description: "DQ rule template rows reject Dimension 'Conformity' and any Frequency other than Daily, Weekly or Monthly (Hourly, On Demand and Real-time give PARTIAL_COMPLETED); Primary Glossary takes the term name only, not 'Name |…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-260"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC DQ rule template import: allowed values and the Output Port Name question

DQ rule template rows reject Dimension 'Conformity' and any Frequency other than Daily, Weekly or Monthly (Hourly, On Demand and Real-time give PARTIAL_COMPLETED); Primary Glossary takes the term name only, not 'Name | RefID'; AI System and AI Model rows need Lifecycle Published. The kit's own files disagree on the output port: the setup guide says Output Port Name DQ_RESULT, the architecture note says the ICDQ rule's output port must be named exactly Output. Its troubleshooting table says Measuring Method TechnicalScript never yields scores: use InformaticaCloudDataQuality with the rule specification's frsId as Technical Rule Reference. Refines [L-CDGC-215](../cdgc/L-CDGC-215.md).

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
