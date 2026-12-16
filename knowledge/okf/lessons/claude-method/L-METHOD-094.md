---
type: "IDMC Lesson"
title: "Test a reference skill against a no-skill control; the failure mode is retrieval cost"
description: "Run the control (skill withheld) first, and withhold every copy (source, generated and installed folders) or the baseline is contaminated."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-094"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test a reference skill against a no-skill control; the failure mode is retrieval cost

Run the control (skill withheld) first, and withhold every copy (source, generated and installed folders) or the baseline is contaminated. In the July tests (7 to 9 subagent runs over four adversarial scenarios) every run refused the wrong answer, including the controls; the measured failure was retrieval cost (20-50 tool calls, up to 34 files). A single generated answers page (hosts, caps, corrections) cut a cold-start run from 21 to 9 tool calls. Treat subagent "top gaps" reports as leads and grep the skill yourself: 2 of 5 reported gaps were already covered. Newer evidence: [L-METHOD-156](../claude-method/L-METHOD-156.md).

# Evidence

Tool calls fell from 21 to 9 after the answers page[^evidence]

[^evidence]: Field evidence
