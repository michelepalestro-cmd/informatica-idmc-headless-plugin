---
type: "IDMC Lesson"
title: "Generated-code self-tests need Python on the Secure Agent: answer 'Proceed without testing'"
description: "File cleansing and anonymization runs generate Python code and then try to test it on the org's agent; without Python (Pandas and PyArrow) enabled for the data gateway the test fails ('error in the secure agent', 'canno…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-109"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generated-code self-tests need Python on the Secure Agent: answer 'Proceed without testing'

File cleansing and anonymization runs generate Python code and then try to test it on the org's agent; without Python (Pandas and PyArrow) enabled for the data gateway the test fails ('error in the secure agent', 'cannot validate ... secure agent'). Click 'Proceed without testing' plus Send: the plan completes and flags what it could not fix. A duplicate-customer run gave a strong diagnosis and survivorship code but never rendered the final golden-record table ('Results will be shown as available').

# Evidence

Every cleansing run's self-test failed with a secure-agent error; 'Proceed without testing' completed them[^evidence]

[^evidence]: Field evidence
