---
type: "IDMC Lesson"
title: "CLAIRE GPT 'Query the data' executes through a Secure Agent in the org"
description: "CLAIRE GPT's NL-to-SQL execution on a warehouse goes through the Data Gateway service of a runtime environment in that org (L-AGENT-097), so stopping that agent breaks the data prompts even when no data jobs remain on i…"
tags: ["agent", "gotcha", "443"]
x-idmc-id: "L-AGENT-051"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT 'Query the data' executes through a Secure Agent in the org

CLAIRE GPT's NL-to-SQL execution on a warehouse goes through the Data Gateway service of a runtime environment in that org ([L-AGENT-097](../agent/L-AGENT-097.md)), so stopping that agent breaks the data prompts even when no data jobs remain on it; glossary, lineage and search prompts keep working. With the agent stopped, a 'Query the data' prompt answers: 'I couldn't execute the data query because the underlying data service connection is currently unavailable ... ensure the data gateway service is running.' Recovery: start the agent (if its systemd unit shows 'failed' because the graceful stop outran its timeout, run `systemctl reset-failed <unit>` and then `systemctl start <unit>`); the agent was READY within minutes and `IDMC_Data_Gateway_Service` RUNNING about 7 minutes after the start, after which the same prompt answered in 96 s. The gateway logs under `<agent_home>/apps/IDMC_Data_Gateway_Service/<ver>/log/system/log/` and holds long-lived :443 tunnels to the vendor cloud, so it opens no new connection per query and a new-connection sampler cannot show that it is in the path ([L-METHOD-123](../claude-method/L-METHOD-123.md)). The gateway also parses the warehouse key more strictly than CDI ([L-CONN-035](../connections/L-CONN-035.md)). Keep that agent running until another runtime of the org runs the gateway.

# Evidence

Decision to keep an agent running (2026-09-29); gateway key failures (2026-09-25); agent stopped for about 10 minutes: the prompt failed with that message 4 minutes after the stop, the Data Gateway was RUNNING about 7 minutes after the restart and the re-test passed (chart and SQL returned, 96 s) (2026-09-29)[^evidence]

[^evidence]: Field evidence
