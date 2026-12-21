---
type: "IDMC Lesson"
title: "What the Informatica Cloud Hosted Agent ran, and what still needed a Secure Agent"
description: "In a new org with no Secure Agent, the reserved runtime 'Informatica Cloud Hosted Agent' (v2 id `025000000000002`, the same short id with no org prefix; its federatedId is per org) ran CDI mapping tasks on Salesforce, S…"
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-103"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What the Informatica Cloud Hosted Agent ran, and what still needed a Secure Agent

In a new org with no Secure Agent, the reserved runtime 'Informatica Cloud Hosted Agent' (v2 id `025000000000002`, the same short id with no org prefix; its federatedId is per org) ran CDI mapping tasks on Salesforce, Snowflake (Programmatic Access Token), Databricks and BigQuery connections, embedded Rule Specification transformations, and linear taskflows. Five things failed there and ran on a small Linux Secure Agent instead: Structure Parser (CLAIRE document parsing), Data Profiling, CDQ deduplicate/decision transformations, Tableau V3 targets, and SharePoint Online file transfers that stage bytes in Attachment_File_Path (each has its own lesson with the exact error). Bind only those tasks to the Secure Agent (the task's runtimeEnvironmentId) and keep everything else on the hosted runtime, so the Secure Agent can stay small.

# Evidence

Three demo projects cut over to a new org: every hosted task ran green, the five exceptions failed with the errors quoted in the related lessons and ran on the Secure Agent (2026-10-16)[^evidence]

[^evidence]: Field evidence
