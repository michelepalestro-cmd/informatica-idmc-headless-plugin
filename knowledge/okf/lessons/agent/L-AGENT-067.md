---
type: "IDMC Lesson"
title: "Native agents are invisible to docker ps; find them before deleting a host"
description: "A natively installed agent does not appear in container lists."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-067"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-07"}]
stale_after: "2027-01-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Native agents are invisible to docker ps; find them before deleting a host

A natively installed agent does not appear in container lists. When inventorying a host, look for `/home/*/infaagent/` directories and Java processes named Data_Integration_Server or Metadata_Platform_Service, or ports in the 14xxx range. Agents can share a host with other integration runtimes (for example Apache Camel JBang). Deleting the host takes the agent down for good and every task bound to its runtime environment fails; a deletion-impact analysis said the agent would be de-registered from the org (inferred, not observed). Relocate or document the agent first.

# Evidence

Process lists on two hosts; deletion-impact analysis (2026-09-07)[^evidence]

[^evidence]: Field evidence
