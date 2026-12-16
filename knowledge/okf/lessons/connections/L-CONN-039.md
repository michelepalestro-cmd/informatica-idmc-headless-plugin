---
type: "IDMC Lesson"
title: "Service-account keys used by connections never expire by default: rotate and prove the old key is dead"
description: "User-managed GCP service-account keys never expire unless given a TTL, so old keys accumulate."
tags: ["connections", "security"]
x-idmc-id: "L-CONN-039"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-08"}]
stale_after: "2027-01-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Service-account keys used by connections never expire by default: rotate and prove the old key is dead

User-managed GCP service-account keys never expire unless given a TTL, so old keys accumulate. List them with `gcloud iam service-accounts keys list --iam-account=<sa>@<project>.iam.gserviceaccount.com`, check that a key is not shared by other hosts before deleting a VM, and rotate before a repo goes public or a stack moves. A key committed to git must be rotated at once: the fix is `gcloud iam service-accounts keys delete`, not a history rewrite (purge history as hygiene). Update every consumer, including the IDMC connection's `privateKey`, and confirm in Cloud Logging (principal filter, grouped by `callerIp` and `private_key_id`) that the old key shows no activity.

# Evidence

Key rotated; zero activity on the old key id afterwards (2026-09-08)[^evidence]

[^evidence]: Field evidence
