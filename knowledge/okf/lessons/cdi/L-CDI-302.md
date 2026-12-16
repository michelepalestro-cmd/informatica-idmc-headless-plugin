---
type: "IDMC Lesson"
title: "Tableau V3 target: nativeType char_string is accepted but every string column publishes as '0.0'; use text"
description: "In a generated mapping whose target is the Tableau V3 connector, string ports declared with nativeType `char_string` (Java type String) validated, ran SUCCESS and published the data source, but every value of those colu…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-302"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau V3 target: nativeType char_string is accepted but every string column publishes as '0.0'; use text

In a generated mapping whose target is the Tableau V3 connector, string ports declared with nativeType `char_string` (Java type String) validated, ran SUCCESS and published the data source, but every value of those columns in the published Hyper extract read '0.0'; numeric (`double`) columns were correct. Declaring the same ports with nativeType `text` published the real strings. A green run is not proof here: read the published extract back (Hyper API or a Tableau query) and compare it with the source before pointing a dashboard at it, because a filter on the broken text column silently matches nothing and an unfiltered sum shows the wrong total. Refines [L-CDI-251](../cdi/L-CDI-251.md).

# Evidence

Runs 8 and 9 SUCCESS with grain/channel = '0.0' on all 3 rows, numbers 52/40/100 correct; redeployed with nativeType text, next run published the real labels and the card check passed (2026-10-19)[^evidence]

[^evidence]: Field evidence
