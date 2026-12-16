---
type: "IDMC Lesson"
title: "Back up everything a cleanup touches, and log each write"
description: "Take v3 export packages of the connections, design content, CAI and MDM configuration you will delete (stored privately, because packages can hold secrets); MDM business records as JSON; CDGC glossary and catalog conten…"
tags: ["org-cleanup", "process"]
x-idmc-id: "L-CLEAN-014"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Back up everything a cleanup touches, and log each write

Take v3 export packages of the connections, design content, CAI and MDM configuration you will delete (stored privately, because packages can hold secrets); MDM business records as JSON; CDGC glossary and catalog content as JSON; and the user list. The MDM search returns at most 10,000 records per query (`POST https://<pod>-mdm.<domain>.informaticacloud.com/search/public/api/v1/search` with `{"search":"*","entityType":"<be>","recordOffset":0,"recordsToReturn":1000}`, Bearer JWT plus `IDS-SESSION-ID` and `X-INFA-ORG-ID`), so export larger entities as a union of term and prefix-wildcard queries and check the union count against the entity count. Append every delete and its read-back to a log file.

# Evidence

four backup packages, about 27,000 MDM records and the CDGC content saved before the deletes (2026-09-28)[^evidence]

[^evidence]: Field evidence
