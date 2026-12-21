---
type: "IDMC Lesson"
title: "A Salesforce public link (ContentDistribution) for a server-side copy was refused for the API integration user"
description: "An alternative to moving file bytes through a CAI process is to make a Salesforce public link and let the storage service copy from that URL (Azure 'Put Blob From URL')."
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-158"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce public link (ContentDistribution) for a server-side copy was refused for the API integration user

An alternative to moving file bytes through a CAI process is to make a Salesforce public link and let the storage service copy from that URL (Azure 'Put Blob From URL'). Creating the ContentDistribution was refused for an API-only integration user with INSUFFICIENT_ACCESS_ON_CROSS_REFERENCE_ENTITY. Do not retry it. Moving the bytes through the process (SOAP retrieve, then an attachment, then a PUT) needs no public link and no extra Salesforce permission. A public link would also expose the file to anyone who holds the URL.

# Evidence

ContentDistribution create refused for the integration user; the SOAP-retrieve-to-PUT route worked with the same user (2026-10-26)[^evidence]

[^evidence]: Field evidence
