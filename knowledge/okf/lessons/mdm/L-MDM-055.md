---
type: "IDMC Lesson"
title: "Product 360 Cloud Edition is a different product from MDM SaaS and has no REST API"
description: "Informatica MDM - Product 360 Cloud Edition is an AWS-hosted PIM, not MDM SaaS or Business 360."
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-055"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-27"}]
stale_after: "2026-11-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Product 360 Cloud Edition is a different product from MDM SaaS and has no REST API

Informatica MDM - Product 360 Cloud Edition is an AWS-hosted PIM, not MDM SaaS or Business 360. Its automation is empty marker files (`do_deploy.txt`, `do_deploy_web.txt`, `stop_server.txt`, `restart_server.txt`) dropped into an S3 customization folder that a cron scans; workflows deploy through the ActiveVOS console; DEV to QA to PROD promotion is a support ticket with a window of at least 4 hours. Before answering a P360 question from MDM SaaS evidence, grep the org's privileges for `p360`, `s360`, `catalog.item` or `supplier360`. Supersedes [L-MDM-067](../mdm/L-MDM-067.md).

# Evidence

P360 Cloud Edition Configuration and Customization Guide v10.0; zero P360-family privileges on the probed org (2026-07-26/27)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-067](../mdm/L-MDM-067.md)
