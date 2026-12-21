---
type: "IDMC Lesson"
title: "Process Server deploy.sh deletes the Tomcat context descriptor when conf/Catalina/localhost exists"
description: "`deploy.sh` runs `[ -d conf/Catalina/localhost ] || mv host.name localhost` and then `rm -rf host.name`."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-072"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process Server deploy.sh deletes the Tomcat context descriptor when conf/Catalina/localhost exists

`deploy.sh` runs `[ -d conf/Catalina/localhost ] || mv host.name localhost` and then `rm -rf host.name`. If an empty `localhost/` directory already exists, the context descriptor `process-engine.xml` (allowLinking plus `jdbc/ProcessEngine`) is deleted instead of moved; Tomcat then refuses the symlinked `WEB-INF/web.xml`, the webapp deploys empty in about 37 ms and every request, `/process-engine/status` included, returns 404. Also confirm `conf/ae.keystore` and `ae.cacerts` exist under `apps/process-engine/conf` (copy them from `<peVersion>/conf/certs`), or port 7443 never binds.

# Evidence

Empty webapp deploy; 7443 bound after the keystore copy (2026-09-23/24)[^evidence]

[^evidence]: Field evidence
