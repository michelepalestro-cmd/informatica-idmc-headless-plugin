---
type: "IDMC Lesson"
title: "Empty fields: a CAI process omits empty outputs from its JSON response, and a Salesforce PATCH that carries an empty field blanks it"
description: "When a process output field evaluates to empty, the REST response of the published process leaves the key out instead of returning an empty string or null."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-114"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Empty fields: a CAI process omits empty outputs from its JSON response, and a Salesforce PATCH that carries an empty field blanks it

When a process output field evaluates to empty, the REST response of the published process leaves the key out instead of returning an empty string or null. A caller that indexes the key directly fails on exactly the records where the optional output is empty (for example normalized first and last name parts when only a full name was sent). Read every optional output with a default (`resp.get('field', '')`), and add new outputs to a process without assuming old callers will see them. In the other direction, a Salesforce upsert (`PATCH .../sobjects/<Object>/<ExternalIdField>/<value>`) that carries a field with an empty value sets that field empty: build the request body from the fields that have values and omit the rest instead of sending blanks.

# Evidence

Observed on a cleansing process after optional name-part outputs were added: the keys were absent for records without those parts (2026-09-28); the PATCH behaviour recorded in a review of the real-time CRM writes (2026-10-03)[^evidence]

[^evidence]: Field evidence
