---
type: "IDMC Lesson"
title: "Switch a governance-facts feed to another org only after a per-kind dry-run diff"
description: "Before pointing a feed that copies catalog facts (glossary terms, classifications, rule specifications, lineage edges) into a dashboard from the source org to the target org, run its collector against both orgs without…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-119"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Switch a governance-facts feed to another org only after a per-kind dry-run diff

Before pointing a feed that copies catalog facts (glossary terms, classifications, rule specifications, lineage edges) into a dashboard from the source org to the target org, run its collector against both orgs without loading and diff each kind item by item. Switch only when the target meets the baseline, back up every edited script, force one refresh and compare the loaded counts. In the recorded case the only difference was three retired duplicate terms that existed only in the old org, so the switch improved the dashboard.

# Evidence

Dry runs against both orgs, a diff per kind, one forced reload with counts compared[^evidence]

[^evidence]: Field evidence
