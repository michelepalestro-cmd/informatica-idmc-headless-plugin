---
type: "IDMC Lesson"
title: "CLAIRE GPT creates, tests and publishes a DQ rule: the plan buttons only fill the input, so press Send"
description: "A prompt such as 'Create a data quality rule that checks that the `<column>` column in the `<warehouse>` table `<table>` is a valid `<format>`' finds the asset, drafts a rule specification (name, dimension, field, logic…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT creates, tests and publishes a DQ rule: the plan buttons only fill the input, so press Send

A prompt such as 'Create a data quality rule that checks that the `<column>` column in the `<warehouse>` table `<table>` is a valid `<format>`' finds the asset, drafts a rule specification (name, dimension, field, logic) and shows a 7-step plan. Clicking 'Yes, proceed with the plan' only puts that text in the message box: press Send (or Enter), or nothing happens. That is why automated runs saw 'nothing after proceed'. After Send it generates the dictionaries and script plus test data, tests the rule (for example '100.0% Rules Generated'), and asks 'Publish Rules / Don't Publish Rules'. Publish (again plus Send) creates a CDQ rule specification in the CLAIRE project and folder in about 4 minutes end to end, visible in `GET /public/core/v3/objects?q=type=='RULE_SPECIFICATION'`. A rule that already exists runs all 7 steps and ends with '0 new DQ rules ... duplicate', so demo with a rule that is not yet published. Publishing does not run the rule; that still takes a DQ task or mapping. This overturns the 'rule recommend/generate after proceed' failure listed in [L-MCP-058](../claire-mcp/L-MCP-058.md).

# Evidence

Duplicate case, generate-and-test without publish, and full publish with the new asset read back over REST (2026-09-30)[^evidence]

[^evidence]: Field evidence
