---
type: "IDMC Lesson"
title: "A CAI process name whose first imports failed can stay unroutable: 'No plan found for service' after a later successful publish"
description: "After two failed imports of a new process, an import under the same name succeeded and the publish reported SUCCESS."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-157"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI process name whose first imports failed can stay unroutable: 'No plan found for service' after a later successful publish

After two failed imports of a new process, an import under the same name succeeded and the publish reported SUCCESS. Even so, `POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt/<processName>` kept answering 'No plan found for service' on repeated calls. The same process XML imported under a new name answered on its first call. When the first import of a new process fails, use throwaway names while you fix the package, and import the final name only when you expect it to succeed.

# Evidence

Same XML: the old name stayed unroutable after a SUCCESS publish across repeated invokes; a new name answered on the first invoke (2026-10-26)[^evidence]

[^evidence]: Field evidence
