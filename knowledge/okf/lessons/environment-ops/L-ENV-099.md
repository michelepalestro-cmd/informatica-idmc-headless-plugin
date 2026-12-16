---
type: "IDMC Lesson"
title: "When a scan runs through a temporary tunnel, keep the tunnel separate from the polling loop, or one DNS error tears it down mid-scan"
description: "A Tableau scan reached its server through a temporary SSH tunnel to the scanning agent (L-CDGC-199)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-099"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When a scan runs through a temporary tunnel, keep the tunnel separate from the polling loop, or one DNS error tears it down mid-scan

A Tableau scan reached its server through a temporary SSH tunnel to the scanning agent ([L-CDGC-199](../cdgc/L-CDGC-199.md)). The helper script polled the catalog job and closed the tunnel in its cleanup. A transient DNS failure crashed the poll, the cleanup closed the tunnel, and the running scan lost its server. Run the tunnel as its own process for the whole scan window. Make the poll retry DNS and socket errors (read timeouts included) instead of exiting, and close the tunnel only after the job reaches a final state (COMPLETED, PARTIAL_COMPLETED, FAILED, CANCELLED).

# Evidence

a scan failed after a DNS error ended the helper and its cleanup closed the tunnel; with the reworked helper the tunnel stayed up through DNS blips and the scan completed (2026-10-26)[^evidence]

[^evidence]: Field evidence
