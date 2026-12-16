---
type: "IDMC Lesson"
title: "Answer 'how does our pipeline do X' from the exported live assets and run history, not from docs or memory: the remembered method was the wrong component"
description: "Asked for a prompt explaining how address verification works, the session first wrote one from docs and memory."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-145"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Answer 'how does our pipeline do X' from the exported live assets and run history, not from docs or memory: the remembered method was the wrong component

Asked for a prompt explaining how address verification works, the session first wrote one from docs and memory. The user pushed back twice ('go into IDMC and look at how I've done it'). Exporting the live mapping showed the method was not the remembered Data Quality Verifier transformation. It was a CDI Java transformation calling the cloud Address Verification REST service in Certified mode ([L-DQ-132](../dq-profiling/L-DQ-132.md)), reading from and writing back to the warehouse. The reliable order: list the folder's assets, read run history for the ones that actually ran, v3-export one and read its transformation code, then write the explanation. Quote dates and say what was not re-checked. Refines [L-DQ-132](../dq-profiling/L-DQ-132.md). Newer evidence: [L-METHOD-157](../claude-method/L-METHOD-157.md).

# Evidence

4 sharded mappings found by inventory + run history + one v3 export; first draft written from memory had the wrong verification path (2026-11-03)[^evidence]

[^evidence]: Field evidence
