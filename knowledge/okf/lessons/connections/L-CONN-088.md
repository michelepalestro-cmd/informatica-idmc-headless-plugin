---
type: "IDMC Lesson"
title: "Salesforce org storage full surfaces as HTTP 500 from the real-time process; reverse-ETL windows refill it; deletes free nothing until the Recycle Bin is emptied"
description: "Every insert fails with STORAGE_LIMIT_EXCEEDED once a small (5 MB data) Salesforce org is full; a CAI process that upserts the contact returns 500 to its caller, while batch upserts of existing rows keep succeeding (upd…"
tags: ["connections", "gotcha", "500", "HTTP 500"]
x-idmc-id: "L-CONN-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce org storage full surfaces as HTTP 500 from the real-time process; reverse-ETL windows refill it; deletes free nothing until the Recycle Bin is emptied

Every insert fails with STORAGE_LIMIT_EXCEEDED once a small (5 MB data) Salesforce org is full; a CAI process that upserts the contact returns 500 to its caller, while batch upserts of existing rows keep succeeding (updates need no new storage). Deleted records keep counting until the Recycle Bin is emptied, which REST cannot do (SOAP `emptyRecycleBin` only). The API user can empty (and undelete) ONLY records it deleted itself: records an admin deleted return 'insufficient access rights' on both, so only the admin (or Modify All on the objects) can purge them. A client-credentials OAuth flow runs as the connected app's Run-As user, so it grants nothing extra. Probe headroom with one insert, delete and empty before any test burst, and keep test identities out of the CRM at the source. An org that keeps refilling usually has reverse-ETL tasks that re-upsert every child record of a rolling window (60 days here) on each lane run: they re-create whatever you delete within minutes, so purging and emptying the bin bought only hours (the org filled three times in four days). Fix it at the source: narrow the window in each task's customQuery (60 to 7 days through the v2 mttask GET-edit-POST, [L-CDI-196](../cdi/L-CDI-196.md), read back), delete the older rows once with a backup and run `emptyRecycleBin` on exactly those ids, then schedule a daily retention job (delete rows older than the window plus 1 day, empty those ids, run the insert/delete/empty headroom probe, alert on failure). Traps: `queryAll` keeps listing IsDeleted rows after `emptyRecycleBin`, and an INVALID_ID_FIELD on them means they are already purged and free nothing, so IsDeleted counts are not reclaimable space; storage accounting lags about a minute after a purge, so trust a one-row insert probe over counts (the sync user may not be able to read the org's storage figure at all); after a purge child records can lose their parent lookup, so select bin rows to empty with `IsDeleted = true AND SystemModstamp > <purge time>`. Metrics that need more history than the CRM keeps read 0 there: compute them in the warehouse. A lane controller that fails a whole lane on a Salesforce WARNING marks lanes FAILED although the warehouse targets landed: classify CRM-only warnings separately ([L-CDI-205](../cdi/L-CDI-205.md)). A minimum-access API profile does not see `DataStorageMB` in `/limits`, so the one-row probe is its only headroom reading.

# Evidence

insert probe 201 + delete 204 + emptyRecycleBin true; 51 admin-deleted records refused; client-credentials identity = integration user; the org filled three times in four days, traced to three window upserts; after the change 784 older rows deleted and emptied (784/784), about 1,930 of about 2,560 records in use, the probe passed twice and the failing lanes returned to SUCCESS; emptyRecycleBin answered INVALID_ID_FIELD on 70 rows queryAll still listed (2026-09-29 to 2026-10-01); /limits listed no DataStorageMB for the minimum-access API profile (2026-09-29)[^evidence]

[^evidence]: Field evidence
