---
type: "IDMC Lesson"
title: "Agent installer info also returns checksumDownloadUrl; installer and .sha256 come from a public CDN with no session"
description: "`GET /api/v2/agent/installerInfo/<win64|linux64>` returns `{\"@type\",\"downloadUrl\",\"installToken\",\"checksumDownloadUrl\"}`; `checksumDownloadUrl` points at a `<installer>_<platform>.sha256` file next to the installer."
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-131"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent installer info also returns checksumDownloadUrl; installer and .sha256 come from a public CDN with no session

`GET /api/v2/agent/installerInfo/<win64|linux64>` returns `{"@type","downloadUrl","installToken","checksumDownloadUrl"}`; `checksumDownloadUrl` points at a `<installer>_<platform>.sha256` file next to the installer. Both URLs are public CDN downloads that need no session header, so a headless installer can fetch the binary and verify its SHA-256 before running it (and skip a re-download when the local file already matches). Refines [L-AGENT-001](../agent/L-AGENT-001.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
