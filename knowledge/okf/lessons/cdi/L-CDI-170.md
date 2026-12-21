---
type: "IDMC Lesson"
title: "Salesforce targets: API v64+, hosted runtime if needed, parents first, external-ID relationships"
description: "- Use a Salesforce connection on API version 64 or newer."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-170"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce targets: API v64+, hosted runtime if needed, parents first, external-ID relationships

- Use a Salesforce connection on API version 64 or newer. If the Secure Agent's Salesforce connector misbehaves, run those tasks on a hosted runtime. - Upsert on external ids, with the source columns aliased to API field names. Checkbox fields need 1/0, and the connector dropped SOAP long fields. - Order parents before children, and map merged duplicates to the golden survivor's key. - Prefer child upserts through external-ID relationship fields over Id read-back tasks ([L-CDI-118](../cdi/L-CDI-118.md)). - Gate every upsert on DQ volume ([L-CDI-091](../cdi/L-CDI-091.md)). - For live counts when both a batch read-back and a real-time path write the CRM, count the read-back plus the real-time upserts newer than the last read-back (the read-back alone missed 19 recent records; [L-CAI-113](../cai/L-CAI-113.md)). - **One mapping can replace the whole chain:** eleven serial Salesforce copy tasks (accounts, account-id read-back, contacts, contact-id read-back, child objects, activities, invoices, a DQ scorecard object) were folded headless into one mapping with eleven flows in the old parent-before-child order, each an Upsert on an external id with nulls not sent, non-bulk, fields mapped by name and the source SQL copied verbatim; edit it by exporting, changing the source customQuery and re-importing OVERWRITE. The Salesforce step took 85-92 s for about 3,100 rows to 11 targets and made about 30-40 counted Salesforce API calls per run (one login per flow, upserts in batches of 200); jobs per lane run fell from 11 (full) or 5 (event lane) to 1, about 175 fewer a day. Parity before the swap: the SQL columns equal the mapping's source ports, target ports and Salesforce fields for every flow; an updates-only test run (created-since = 0 on every object); after the live run Salesforce equals the SQL output for every source key. Keep the old tasks as the rollback path for a week.

# Evidence

an 11-task SaaS block ran in every full cycle; 642 contacts plus related objects written; 7 lane runs after the one-mapping swap all SUCCESS, Salesforce = SQL for 8 objects (15 to 748 rows each) with 0 missing and 0 mismatches, 0 records created by the test run (2026-10-03)[^evidence]

[^evidence]: Field evidence
