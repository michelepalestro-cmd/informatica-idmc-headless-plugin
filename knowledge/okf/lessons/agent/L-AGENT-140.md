---
type: "IDMC Lesson"
title: "Secure Agent installer: custom directory with -DUSER_INSTALL_DIR, and the consoleAgentManager maintenance operations"
description: "The silent installer installs into `~/infaagent` of the installing user unless you pass `-DUSER_INSTALL_DIR=<dir>` (`agent64_install_ng_ext.<build>.bin -i silent -DUSER_INSTALL_DIR=/opt/infaagent`); `-i console` prompts…"
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-140"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Secure Agent installer: custom directory with -DUSER_INSTALL_DIR, and the consoleAgentManager maintenance operations

The silent installer installs into `~/infaagent` of the installing user unless you pass `-DUSER_INSTALL_DIR=<dir>` (`agent64_install_ng_ext.<build>.bin -i silent -DUSER_INSTALL_DIR=/opt/infaagent`); `-i console` prompts for the folder. Plan at least 15 GB plus staging space, and make the host name resolve forward and reverse. Besides configure/configureToken/getStatus (a fresh install reports NOT_CONFIGURED), `consoleAgentManager.sh` offers `isConfigured`, `isConfigurationValid`, `updateStatus` (refresh after network changes), `removePackages`, `removeApps`, `shutdownNoLog` and `logMessage`. Register with `configureToken` and an install token ([L-AGENT-002](../agent/L-AGENT-002.md)) rather than `configure <user> <password>`, which puts the password on the command line.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
