---
type: "IDMC Lesson"
title: "util:getOrganizationId() can return the literal 'public'; combine it with an orgid URN"
description: "A logging framework guards every org-id lookup with `if (util:getOrganizationId() = 'public') then string-join((util:getOrganizationId(), util:resolveURN('urn:environment:orgid')), ':') else util:getOrganizationId()`, i…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-207"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# util:getOrganizationId() can return the literal 'public'; combine it with an orgid URN

A logging framework guards every org-id lookup with `if (util:getOrganizationId() = 'public') then string-join((util:getOrganizationId(), util:resolveURN('urn:environment:orgid')), ':') else util:getOrganizationId()`, i.e. on some runtimes (apparently the agent process engine) the function returns `public` instead of the org id. Keep `urn:environment:orgid` mapped on every agent and test the value before writing it to logs or using it in URLs. Refines [L-CAI-178](../cai/L-CAI-178.md).

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
