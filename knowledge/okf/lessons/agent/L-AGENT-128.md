---
type: "IDMC Lesson"
title: "agent.do form details: CRLF newlines, whitespace-only 'overrides', custom-row ids and limits, ignored system rows"
description: "Engine rows are `engineConfigKey` (= `<versioned service key><type><name>`, e.g."
tags: ["agent", "gotcha", "512"]
x-idmc-id: "L-AGENT-128"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# agent.do form details: CRLF newlines, whitespace-only 'overrides', custom-row ids and limits, ignored system rows

Engine rows are `engineConfigKey` (= `<versioned service key><type><name>`, e.g. `process-engine15124581clusterprimary-node`) / `Value` / `Default` / `Overriden`; edit sets `...Overriden=true`, reset writes the default and `false`; `engineConfigSensitive` is sent only when checked. Send newlines as CRLF; the server flags a value as overridden when it differs from the default only by line endings or trailing whitespace, so compare normalised values before treating it as an override. A new Custom Configuration row needs `engineCustomConfigIdInput` = current epoch milliseconds, name at most 255 and value at most 512 characters on one line; with no custom rows the form must still submit one template row with `-1` values. The agent's own `sysConfig*` rows (AGENTCORE_LOG4J etc.) are accepted with no error but never stored, and Process Server changes are not applied until that service is restarted (OI Data Collector redeploys itself). Refines [L-AGENT-088](../agent/L-AGENT-088.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
