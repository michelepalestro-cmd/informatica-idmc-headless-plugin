---
type: "IDMC Lesson"
title: "Scan a Tableau Server that only the corporate network reaches: a temporary reverse SSH tunnel to the scanning agent"
description: "When the Secure Agent that runs catalog scans cannot reach the Tableau Server (L-CDGC-194) but a workstation can, open `ssh -N -R 127.0.0.1:<port>:<tableau-host>:<port> <agent-host>` from the workstation and add `127.0.…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-199"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scan a Tableau Server that only the corporate network reaches: a temporary reverse SSH tunnel to the scanning agent

When the Secure Agent that runs catalog scans cannot reach the Tableau Server ([L-CDGC-194](../cdgc/L-CDGC-194.md)) but a workstation can, open `ssh -N -R 127.0.0.1:<port>:<tableau-host>:<port> <agent-host>` from the workstation and add `127.0.0.1 <tableau-host>` to the agent host's /etc/hosts, so the server keeps its real name in the catalog. Enable the Tableau V3 connector on the agent's runtime environment, create a Tableau V3 connection (tableauProduct 'Tableau Server', authMethod 'Username & Password', connectionURL = the plain server URL `http://<host>:<port>` with no /api suffix: with /api/<version> the test answers 404003 Resource Not Found; site empty for the default site), and scan. Keep the tunnel up only for the scan, then remove the hosts line and kill the ssh process; on Windows a stopped background shell can leave ssh.exe running, so check the agent host for the listener afterwards. Enabling a connector can roll the Data Integration Server: a scan started in that window fails at Test Connection, so wait until every agent engine reports RUNNING. Clear it with the network owner first: the tunnel lets an outside host reach an internal server.

# Evidence

Tableau Server 2021.4 scanned from a cloud VM agent through a laptop tunnel; connection test 200, a wrong password gave 401001 Signin Error; scan PARTIAL_COMPLETED with workbooks, dashboards, worksheets and data sources cataloged (2026-10-16)[^evidence]

[^evidence]: Field evidence
