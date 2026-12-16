---
type: "IDMC Lesson"
title: "Never send free text while 'Publish Rules / Don't Publish Rules' is showing: CLAIRE takes it as consent and publishes"
description: "After a rule is generated and tested, CLAIRE shows 'Publish Rules' and 'Don't Publish Rules'."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never send free text while 'Publish Rules / Don't Publish Rules' is showing: CLAIRE takes it as consent and publishes

After a rule is generated and tested, CLAIRE shows 'Publish Rules' and 'Don't Publish Rules'. A scripted follow-up typed at that moment ('Create it as a reusable rule specification that is not tied to any data source.') was taken as consent, and the rule specification was published to the CLAIRE project and folder. Treat any reply at that prompt as possibly binding: click 'Don't Publish Rules' (plus Send) or stop the conversation, and only then type. Audit with `GET /public/core/v3/objects?q=type=='RULE_SPECIFICATION'` by update time after any automated run (harness guard: [L-UI-030](../ui-automation/L-UI-030.md)).

# Evidence

A rule specification was published with nobody clicking Publish; read back over v3 objects[^evidence]

[^evidence]: Field evidence
