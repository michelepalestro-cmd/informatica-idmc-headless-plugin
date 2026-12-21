---
type: "IDMC Lesson"
title: "Tableau V3 on a Linux Secure Agent: make hyperd executable, and delete the previous .hyper in the DIS working directory before each run"
description: "After the Tableau V3 package is downloaded, its bundled `hyperd` (`<agent_home>/downloads/package-TableauV3*/package/tableauv3/thirdparty/informatica.tableauv3/hyper/hyperd`) arrived with mode 644, so the writer cannot…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-21"}]
stale_after: "2027-02-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau V3 on a Linux Secure Agent: make hyperd executable, and delete the previous .hyper in the DIS working directory before each run

After the Tableau V3 package is downloaded, its bundled `hyperd` (`<agent_home>/downloads/package-TableauV3*/package/tableauv3/thirdparty/informatica.tableauv3/hyper/hyperd`) arrived with mode 644, so the writer cannot start Hyper. The writer builds the extract in the DIS working directory (`<agent_home>/apps/Data_Integration_Server/<ver>/ICS/main/bin/rdtm`) and refuses to overwrite a leftover file of the same name. A mapping-task pre-processing command handles both on every run: `chmod 755 <...>/hyperd; rm -f <agent_home>/apps/Data_Integration_Server/*/ICS/main/bin/rdtm/<name>.hyper` (the globs survive package and DIS version rolls). Staging goes to /tmp.

# Evidence

Runs failed until the pre-command was set; with it every run published (2026-10-10, 2026-10-19, 2026-10-21 session logs)[^evidence]

[^evidence]: Field evidence
