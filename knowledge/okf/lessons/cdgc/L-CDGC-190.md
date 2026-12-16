---
type: "IDMC Lesson"
title: "Stitch a Salesforce connection reference onto the Salesforce source's Organization root"
description: "For an IICS source whose tasks read Salesforce, MERGE the reference `<iicsSourceId>_<CONNECTION NAME>://<CONNECTION NAME>~core.DataSource` (the name is upper-cased) onto `{\"externalId\": \"<sfSourceId>://<OrgName>~com.inf…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-190"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stitch a Salesforce connection reference onto the Salesforce source's Organization root

For an IICS source whose tasks read Salesforce, MERGE the reference `<iicsSourceId>_<CONNECTION NAME>://<CONNECTION NAME>~core.DataSource` (the name is upper-cased) onto `{"externalId": "<sfSourceId>://<OrgName>~com.infa.odin.models.Salesforce.Organization", "origin": "<sfSourceId>", "isCaseSensitive": false, "location": "<sfSourceId>://<sfSourceId>/<OrgName>"}` (OrgName = the Salesforce org's company name, as the scan cataloged it). The job took about 6 minutes; afterwards each Salesforce field read showed an inbound hop from `<OrgName>/<Object>/<Field>` into the task and an outbound hop to the target column, without a rescan.

# Evidence

connectionAssignment MERGE job COMPLETED, then asset lineage segments read hop by hop (2026-10-12)[^evidence]

[^evidence]: Field evidence
