---
type: "IDMC Lesson"
title: "Azure CLI behind a TLS-intercepting corporate proxy fails with 'Certificate verification failed': trust the proxy's root CA"
description: "On a laptop whose HTTPS exits through an inspecting proxy, Azure CLI calls (including the `vm run-command invoke` used to drive an agent VM) can fail mid-session with 'Certificate verification failed."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-129"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Azure CLI behind a TLS-intercepting corporate proxy fails with 'Certificate verification failed': trust the proxy's root CA

On a laptop whose HTTPS exits through an inspecting proxy, Azure CLI calls (including the `vm run-command invoke` used to drive an agent VM) can fail mid-session with 'Certificate verification failed. This typically happens when using Azure CLI behind a proxy that intercepts traffic with a self-signed certificate.' Export the proxy's root CA and point `REQUESTS_CA_BUNDLE` at a bundle that contains it (the CLI's Python honours it); do not disable verification. It can appear intermittently when the egress path changes, so make scripts that drive a VM through az surface this error instead of a generic failure.

# Evidence

2026-10-03: the error ended a run-command loop mid-task; split egress (proxy and direct paths) observed 2026-09-16. The CA-bundle fix is the CLI's documented remedy, not re-tested in this session[^evidence]

[^evidence]: Field evidence
