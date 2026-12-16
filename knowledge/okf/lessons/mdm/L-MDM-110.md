---
type: "IDMC Lesson"
title: "MDM SaaS approval workflow: copy the MDM Multi-Step Approval Template and grant Workflow Approver"
description: "Business events route record changes through a CAI process copied from the 'MDM Multi-Step Approval Template' in the Business360 folder of Application Integration; outcome buttons are a semicolon-delimited Task Actions…"
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-110"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS approval workflow: copy the MDM Multi-Step Approval Template and grant Workflow Approver

Business events route record changes through a CAI process copied from the 'MDM Multi-Step Approval Template' in the Business360 folder of Application Integration; outcome buttons are a semicolon-delimited Task Actions string (e.g. Approve;Reject). A role appears in the event's Approvers list only with the Workflow Approver privilege on its Features tab, and only custom roles can be edited in B360 Console Security (predefined roles such as Customer 360 Data Steward cannot). Approvers need the Business360ProcessExecutor role to open the Workflow Inbox.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
