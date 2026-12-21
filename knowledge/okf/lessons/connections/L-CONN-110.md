---
type: "IDMC Lesson"
title: "A Salesforce password login depends on the agent's egress IP: the same credentials work from an agent inside the org's trusted ranges and fail LOGIN_MUST_USE_SECURITY_TOKEN from another"
description: "A connection that tests fine on one runtime environment can fail on another with LOGIN_MUST_USE_SECURITY_TOKEN: the first agent's public IP is in the org's Network Access (or profile login IP) ranges, the second is not,…"
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-110"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce password login depends on the agent's egress IP: the same credentials work from an agent inside the org's trusted ranges and fail LOGIN_MUST_USE_SECURITY_TOKEN from another

A connection that tests fine on one runtime environment can fail on another with LOGIN_MUST_USE_SECURITY_TOKEN: the first agent's public IP is in the org's Network Access (or profile login IP) ranges, the second is not, and the security token kept with the credentials may be stale (it resets whenever the password changes, so resetting it breaks every other connection of that user). Options: add the second agent's egress IP to Network Access (an admin click), or supply a current token; a Connected App with client credentials is not an option for the CDI connector. Find the egress IP with a curl to an IP echo service from the agent host. Newer evidence: [L-CONN-141](../connections/L-CONN-141.md).

# Evidence

one user, two agents: test OK on one, LOGIN_MUST_USE_SECURITY_TOKEN on the other[^evidence]

[^evidence]: Field evidence
