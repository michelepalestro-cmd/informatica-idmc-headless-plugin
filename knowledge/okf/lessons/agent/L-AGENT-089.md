---
type: "IDMC Lesson"
title: "A Process Server that restart-loops on a missing ae.keystore lost its database port to another Postgres"
description: "Every Process Server version ships `localhost:5432/activevos` hardcoded in `bin/*.sh` and `conf/Catalina/*/process-engine.xml`."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-089"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Process Server that restart-loops on a missing ae.keystore lost its database port to another Postgres

Every Process Server version ships `localhost:5432/activevos` hardcoded in `bin/*.sh` and `conf/Catalina/*/process-engine.xml`. If another Postgres already owns 5432 on the host, the deploy script's Liquibase update reaches the wrong server (FATAL password authentication failed for the Process Server DB user), prints 'Process Server update failed', and exits before `configureCerts.sh` copies `ae.keystore`, `crypto.properties` and `tomcat-users.xml` into `<agent_home>/apps/process-engine/conf`. Tomcat then fails its HTTPS connector ('Error creating SSLContext ... conf/ae.keystore (No such file or directory)'), port 7443 never opens, the status check against `https://localhost:7443/process-engine/status` is refused, and the service restarts every ~2 min. Fix as the agent user: change 5432 to a free port in those files and add `port = <p>` plus `listen_addresses = 'localhost'` to every `data/*/user.conf`. Then run `.lcm/stop-wrapper.sh` followed immediately by `.lcm/deploy-wrapper.sh` from the version directory; its pre-check refuses while the running Tomcat still holds shutdown port 7005. Expect 'Deployment completed successfully', the conf files present, and the service RUNNING. A package re-extract restores 5432, and a running `deploy.sh` keeps reading its old inode, so a 10-minute root cron must re-patch the files and re-run stop plus deploy when the newest deploy result in `logs/scripts.log` is a failure.

# Evidence

Deploy completed and service RUNNING after the port move (2026-09-30); the same race broke another agent's Process Server on a same-version redeploy (2026-09-29)[^evidence]

[^evidence]: Field evidence
