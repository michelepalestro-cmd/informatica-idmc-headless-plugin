---
type: "IDMC Lesson"
title: "MDM SaaS match rules: exact fields are case-sensitive; the Resident criterion takes only Attribute_1 and Attribute_2"
description: "Exact-match fields compare case-sensitively (JAMES does not equal James), so do not put firstName or lastName there."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-107"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS match rules: exact fields are case-sensitive; the Resident criterion takes only Attribute_1 and Attribute_2

Exact-match fields compare case-sensitively (JAMES does not equal James), so do not put firstName or lastName there. Use fuzzy fullName plus addressLine1 for person/address rules. On a Resident criterion the optional field types are only Attribute_1 and Attribute_2 (Address_Part2 is not offered).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
