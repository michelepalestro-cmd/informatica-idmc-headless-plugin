---
type: "IDMC Lesson"
title: "CDI-PC is PowerCenter in the customer's own domain, registered to IDMC; IDMC hosts domain management and PC2CDI, and DEI/IDQ modernization reached production only with the optional October 2026 update"
description: "CDI-PC (Cloud Data Integration for PowerCenter) keeps the PowerCenter engine and desktop clients in the customer's on-prem domain; IDMC hosts the Domain Management service (status, alerts, automatic domain updates, lice…"
tags: ["migration", "fact"]
x-idmc-id: "L-MIG-101"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-17"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDI-PC is PowerCenter in the customer's own domain, registered to IDMC; IDMC hosts domain management and PC2CDI, and DEI/IDQ modernization reached production only with the optional October 2026 update

CDI-PC (Cloud Data Integration for PowerCenter) keeps the PowerCenter engine and desktop clients in the customer's on-prem domain; IDMC hosts the Domain Management service (status, alerts, automatic domain updates, licence sync, metering) plus the PC2CDI assess/convert tooling. A Secure Agent only links the domain to IDMC, and the domain goes offline after about 2 hours without IDMC. In the October 2026 release DEI and IDQ modernization (Developer and Analyst tools) moved from preview to production, but only for orgs that take the optional October update (otherwise April 2027); the April update is mandatory within 90 days. The CDI-PC PAM 2026.10 still lists DQ/DEI as unsupported, so check both documents. None of the Product Description Schedule versions 37.0.1 to 39.2 name CDI-PC in the IPU-eligible matrix: CDI-PC meter rates appear only on the org's Metering rate card. Operational Insights alerts cannot be set up for CDI-PC.

# Evidence

CDI-PC Oct 2026 doc set, PowerCenter 10.5.11, PAM 2026.10, CPDS 37.0.1-39.2, Measurement Guide 39.1, Informatica KB 000246690[^evidence]

[^evidence]: Field evidence
