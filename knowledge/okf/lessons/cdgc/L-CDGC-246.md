---
type: "IDMC Lesson"
title: "CDGC classType names: business classes live under com.infa.ccgf.models.governance, technical under com.infa.odin.models"
description: "Business assets use com.infa.ccgf.models.governance.<Class> with BusinessTerm, Metric, Domain, SubDomain, Policy and System; technical examples are com.infa.odin.models.relational.Table, com.infa.odin.models.relational.…"
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-246"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC classType names: business classes live under com.infa.ccgf.models.governance, technical under com.infa.odin.models

Business assets use com.infa.ccgf.models.governance.<Class> with BusinessTerm, Metric, Domain, SubDomain, Policy and System; technical examples are com.infa.odin.models.relational.Table, com.infa.odin.models.relational.Column and com.infa.odin.models.file.File, rolled up under the supertypes Dataset and DataElement (a File is a Dataset). The technical containment chain is core.Resource > core.DataSource (database/schema) > core.Dataset > core.DataElement. Treat these as examples, not a closed list; other categories (Process, Project, AIModel, AISystem, Business Area, Legal Entity, Geography, Regulation) also appear in search. A community import kit spells the subdomain class 'Subdomain' (lower-case d), so confirm the spelling with a class census before hard-coding it.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
