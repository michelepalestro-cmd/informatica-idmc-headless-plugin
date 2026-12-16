---
type: "IDMC Lesson"
title: "Catch, log and rethrow a fault in PROCESS XML: eventContainer, catch faultField=\"faultInfo\", throwInput"
description: "Wrap the risky step in `<eventContainer>` with `<events><catch faultField=\"faultInfo\" interrupting=\"true\"><link targetId=\"<handlerFlow>\" type=\"containerLink\"/></catch></events>`."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-202"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catch, log and rethrow a fault in PROCESS XML: eventContainer, catch faultField="faultInfo", throwInput

Wrap the risky step in `<eventContainer>` with `<events><catch faultField="faultInfo" interrupting="true"><link targetId="<handlerFlow>" type="containerLink"/></catch></events>`. In the handler read `$output.faultInfo[1]/code`, `/reason` and `/detail`; detail can be text or an element, so render it with `switch (true()) case ($d/text()) return $d/text() case ($d/* instance of element()) return util:toXML($d) default return string($d)`. Rethrow to the caller with `<throw><throwInput>` parameters code, reason, detail mapped from `output.faultInfo[1]/...`, and before that cap any status title at `substring(string-join($parts,' '),1,255)`.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
