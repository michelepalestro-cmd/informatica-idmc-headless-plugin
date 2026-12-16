---
type: "IDMC Lesson"
title: "Exported CAI PROCESS.xml / TASKFLOW.xml structure: Item/Entry/<process|taskflow>, input/output/tempFields, a flow of typed steps linked by targetId"
description: "An exported `<name>.PROCESS.xml` or `.TASKFLOW.xml` has root Item with metadata children Name, Description, CreatedBy, CreationDate, ModifiedBy, ModificationDate, Tags, and Entry holding `<process>` or `<taskflow>` (the…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-214"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Exported CAI PROCESS.xml / TASKFLOW.xml structure: Item/Entry/<process|taskflow>, input/output/tempFields, a flow of typed steps linked by targetId

An exported `<name>.PROCESS.xml` or `.TASKFLOW.xml` has root Item with metadata children Name, Description, CreatedBy, CreationDate, ModifiedBy, ModificationDate, Tags, and Entry holding `<process>` or `<taskflow>` (the same step schema). The body has `input/parameter`, `output/field`, `tempFields/field` (each with name, type, description and `options/option name=referenceTo|initialvalue`, referenceTo naming a process object) and `flow` steps: start, assignment (`operation to= source=` with an `expression language=` child, often XQuery), service (`serviceName`, `serviceInput/parameter`), subflow (`subflowPath`), end (`httpStatus`), suspend, container (`type=exclusive` decision or parallel, with nested flow), group, catch, eventContainer. Steps chain through `link targetId=`. Namespace prefixes (types1:, ns1:) differ per export, so parse by local name.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
