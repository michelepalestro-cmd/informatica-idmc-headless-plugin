---
type: "IDMC Lesson"
title: "deploy.sh can delete the Tomcat context descriptor, and a missing keystore keeps port 7443 down"
description: "The engine's `deploy.sh` runs `[ -d conf/Catalina/localhost ] || mv host.name localhost` and then `rm -rf host.name`."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-070"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# deploy.sh can delete the Tomcat context descriptor, and a missing keystore keeps port 7443 down

The engine's `deploy.sh` runs `[ -d conf/Catalina/localhost ] || mv host.name localhost` and then `rm -rf host.name`. If an empty `conf/Catalina/localhost/` already exists, the context descriptor `process-engine.xml` (allowLinking plus the `jdbc/ProcessEngine` resource) is deleted instead of moved; Tomcat then refuses the symlinked `WEB-INF/web.xml`, the webapp deploys empty in about 37 ms, and every request, including `/process-engine/status`, returns 404. Separately, if `conf/ae.keystore` and `ae.cacerts` are missing under `apps/process-engine/conf`, port 7443 never binds; copy them from `<peVersion>/conf/certs`.

# Evidence

observed on one agent (2026-09-23/24); 7443 bound after the keystore copy[^evidence]

[^evidence]: Field evidence
