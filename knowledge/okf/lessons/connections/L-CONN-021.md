---
type: "IDMC Lesson"
title: "GET /api/v2/connector is a type catalog, not what the agent can run"
description: "`GET /api/v2/connector` returned 153 types on one org, 342 on another and 352 on a third; the Product Availability Matrix lists about 301."
tags: ["connections", "overturned"]
x-idmc-id: "L-CONN-021"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET /api/v2/connector is a type catalog, not what the agent can run

`GET /api/v2/connector` returned 153 types on one org, 342 on another and 352 on a third; the Product Availability Matrix lists about 301. It is not what the agent installed: a connection POSTs 200 against any listed type whose adapter was never deployed and fails only at test time, and a package can sit in `downloads/` with no adapter extracted (downloaded, extracted and registered are three states). Sources disagree on whether the list is org-specific (June) or Informatica's sellable catalog (July); either way the per-agent truth is the runtime environment's `connectors.selections[]` with `enabled` flags ([L-AGENT-039](../agent/L-AGENT-039.md)) plus the agent's adapter registry. Check the list for gaps before designing (seen missing on one org: Stripe, so use REST V2; Fabric connectors; OpenAI, so use the generic LLM connector).

# Evidence

Counts 153/342/352 across orgs (2026-06-27 to 2026-09-23); adapter registry inspected (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-079](../connections/L-CONN-079.md)
