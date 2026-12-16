---
type: "IDMC Lesson"
title: "Declarative fault-alert rules kept outside the org and loaded at run time"
description: "The alert handler loads an XML configuration (rules, conditions, actions) from a URL whose location and provider come from URN mappings (`urn:ic:faultAlerts:configuration:url`, `...:provider`)."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-185"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Declarative fault-alert rules kept outside the org and loaded at run time

The alert handler loads an XML configuration (rules, conditions, actions) from a URL whose location and provider come from URN mappings (`urn:ic:faultAlerts:configuration:url`, `...:provider`). Each rule ORs or ANDs conditions of type `equals`, `matches` (regex), `contains` or `starts-with` on an AlertDetails field, each optionally negated with `<not>`. A matching rule runs its actions (`alert-email` or `ignore`, where `ignore` overrides every other action), and if no configuration loads the handler emails a fallback address. Process objects model the configuration, so a guide can edit and test it without republishing the handler.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
