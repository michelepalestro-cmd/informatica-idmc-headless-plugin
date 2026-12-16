---
type: "IDMC Lesson"
title: "Microsoft's MCP catalog lists five Informatica servers with OAuth client-credentials manifests"
description: "Microsoft's Azure MCP repository holds Informatica-authored partner manifests for five servers: Address Verification (`dqverifyaddress`), CDGC Metadata Search (`cdgcsearchmetadata`), Customer Identification (`searchcust…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-136"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Microsoft's MCP catalog lists five Informatica servers with OAuth client-credentials manifests

Microsoft's Azure MCP repository holds Informatica-authored partner manifests for five servers: Address Verification (`dqverifyaddress`), CDGC Metadata Search (`cdgcsearchmetadata`), Customer Identification (`searchcustomer`), Data Provisioning (`dataprovisioning`) and Job Management (`jobmanagement`): the April 2026 five, not the 23 of the public registry ([L-MCP-132](../claire-mcp/L-MCP-132.md)). Each gives the remote as `https://{pod-name}/mcp-servers/public/<context>`, an OAuth2 client-credentials security scheme whose token URL is `https://<domain>.informaticacloud.com/authz-service/oauth/token` (the manifests hard-code dm-us), and the vendor's 'Available MCP servers' help page. Use it as the source when an agent platform built on that catalog (Microsoft Foundry, where the vendor announced the servers GA in May 2026) asks for an Informatica server; for any other server use the public registry and the client-credentials flow in the auth doc.

# Evidence

Informatica partner manifests in Microsoft's public Azure MCP repository (repo HEAD 2026-11-13), read 2026-11-19[^evidence]

[^evidence]: Field evidence
