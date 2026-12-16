---
type: "IDMC Lesson"
title: "The Data Gateway behind CLAIRE 'Query the data' is a licence package, not a service you select"
description: "CLAIRE GPT's data queries run through the Data Gateway service on a Secure Agent of the org (L-AGENT-051)."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-097"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Data Gateway behind CLAIRE 'Query the data' is a licence package, not a service you select

CLAIRE GPT's data queries run through the Data Gateway service on a Secure Agent of the org ([L-AGENT-051](../agent/L-AGENT-051.md)). It is licensed as its own Platform package (`IDMCDataGatewayService`, category Packages, a separate line from `CLAIRE GPT`) and deploys to the agent only on an org that holds that package. Even on an org where it runs it is not listed under Administrator → Runtime Environments → services, so there is nothing to tick, and copying another org's enabled-services list onto a second org cannot bring it. Ask the vendor to add the package to the org, then check for `<agent_home>/apps/IDMC_Data_Gateway_Service/` and its running process, and re-run one 'Query the data' prompt in that org. Once the vendor added the package, the agent received the service's AppSpec for the first time and started deploying it 3 ms later with no selection step; a minor-version AppSpec redeployed it about 20 minutes later. The first 'Query the data' prompt then ran through it: the gateway's own log shows `Executing GBQ Query TargetSQL` and a `Data Gateway ResultSet`, and the answer matched a direct warehouse query.

# Evidence

a licence export lists it as its own Platform package; an org running it shows no such entry in its service list; the second org's agent had no gateway app while the first org's agent ran it (2026-09-30); package added, service deployed and a CLAIRE query executed through it (2026-09-30)[^evidence]

[^evidence]: Field evidence
