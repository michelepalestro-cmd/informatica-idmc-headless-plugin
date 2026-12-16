---
type: "IDMC Lesson"
title: "Copying adapter jars into the agent does not enable a connector"
description: "Connector enablement is a control-plane push: once the connector is selected for the runtime environment, the control plane registers its attributes (which clears APP_105060) and pushes a new DIS appspec, and the agent…"
tags: ["connections", "gotcha", "APP_105060"]
x-idmc-id: "L-CONN-020"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Copying adapter jars into the agent does not enable a connector

Connector enablement is a control-plane push: once the connector is selected for the runtime environment, the control plane registers its attributes (which clears APP_105060) and pushes a new DIS appspec, and the agent downloads the package and deploys the jars itself. Adapter jars copied by hand into plugin folders are not registered and are reconciled away on restart, and `consoleAgentManager` has no install verb. This differs from third-party JDBC driver jars for a connector that is already enabled, which are staged by hand ([L-CONN-049](../connections/L-CONN-049.md)).

# Evidence

Jar-copy attempts failed (2026-09-20/22); package auto-downloaded after enablement (2026-09-14)[^evidence]

[^evidence]: Field evidence
