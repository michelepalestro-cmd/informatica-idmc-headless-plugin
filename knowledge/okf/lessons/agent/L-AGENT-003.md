---
type: "IDMC Lesson"
title: "Prove outbound HTTPS to IDMC from the host before installing"
description: "From the future agent host, a GET to the login endpoint returning 405 (it is POST-only), a 404 from a package path and a 301 from the `https://<domain>.informaticacloud.com` root together prove that egress works."
tags: ["agent", "gotcha", "404", "405"]
x-idmc-id: "L-AGENT-003"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-18"}]
stale_after: "2026-12-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove outbound HTTPS to IDMC from the host before installing

From the future agent host, a GET to the login endpoint returning 405 (it is POST-only), a 404 from a package path and a 301 from the `https://<domain>.informaticacloud.com` root together prove that egress works. A timeout or TLS failure is a firewall or proxy problem to fix before the install.

# Evidence

login 405, package 404, domain root 301 (2026-08-18)[^evidence]

[^evidence]: Field evidence
