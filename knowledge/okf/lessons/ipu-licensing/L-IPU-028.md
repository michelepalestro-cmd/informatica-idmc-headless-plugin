---
type: "IDMC Lesson"
title: "Administrator CSV exports give the agent, licence and connector-endpoint inventory"
description: "The Administrator console's CSV downloads (the menu path was not recorded) produced: Agents (UUID, Agent Group Name, Agent Name, Available Processors, Created On, Updated On, Status, Version, Agent ID); License (UUID, L…"
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-028"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-09"}]
stale_after: "2027-01-07"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Administrator CSV exports give the agent, licence and connector-endpoint inventory

The Administrator console's CSV downloads (the menu path was not recorded) produced: Agents (UUID, Agent Group Name, Agent Name, Available Processors, Created On, Updated On, Status, Version, Agent ID); License (UUID, License Type Name, Service Name, Edition Name, Category such as Mappings / Packages / Connectors / Bundles, License Type such as SUBSCRIPTION, Expiration Date); CAI Connections (UUID, Connection Name, Connector Type, Publication Status, OData Enabled, Runs On Agent Only); Unique Endpoints (UUID, Connection, Connection Type, Pricing Tier, connector property, Service URL, Database, Schema, Host, Username, Created, Last Used, Days Since Last Used). The License export is the licence inventory that REST does not offer, and Unique Endpoints with its Pricing Tier column is the input for connector tier licensing per end point. Treat these files as customer data.

# Evidence

Export files taken from two orgs (2026-09-09)[^evidence]

[^evidence]: Field evidence
