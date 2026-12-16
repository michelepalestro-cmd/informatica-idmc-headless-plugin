---
type: "IDMC Lesson"
title: "Snowflake on a runtime that cannot hold a key file (the Hosted Agent): authenticate with a Programmatic Access Token"
description: "Key-pair auth stores only a path to a key file on the agent host (L-CONN-092), which the Informatica Cloud Hosted Agent cannot offer."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-118"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake on a runtime that cannot hold a key file (the Hosted Agent): authenticate with a Programmatic Access Token

Key-pair auth stores only a path to a key file on the agent host ([L-CONN-092](../connections/L-CONN-092.md)), which the Informatica Cloud Hosted Agent cannot offer. Use the Snowflake Data Cloud connection's `authentication` = `Programmatic Access Token` with connParam `programmaticAccessToken` = the PAT (drop `privateKeyFile`/`privateKeyFilePwd`; user, account, warehouse, role and additionalparam as for key-pair) and bind the connection to the hosted runtime. On the Snowflake side an ACCOUNTADMIN attached an authentication policy that allows PATs with `PAT_POLICY = (NETWORK_POLICY_EVALUATION = ENFORCED_NOT_REQUIRED)` (otherwise a PAT needs a network policy on the user, and the hosted egress IPs would have to be listed) and granted MODIFY PROGRAMMATIC AUTHENTICATION METHODS so the token could be minted. PATs expire (60 days here): record the expiry and rotate the connection secret before it.

# Evidence

Connection test 200 on the hosted runtime; mapping tasks read and wrote Snowflake there; key-pair connections of the same account kept working on Secure Agents (2026-10-16)[^evidence]

[^evidence]: Field evidence
