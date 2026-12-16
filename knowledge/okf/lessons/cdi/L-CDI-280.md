---
type: "IDMC Lesson"
title: "Mapping-task names refuse parentheses (APP_13500): the mapping imports, then the task create fails"
description: "A generated mapping whose name contained '(...)' imported without complaint, but creating its mapping task failed with APP_13500, so the deploy script stopped halfway: the mapping existed and the task did not."
tags: ["cdi", "gotcha", "APP_10500", "APP_13500", "FRS_082"]
x-idmc-id: "L-CDI-280"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mapping-task names refuse parentheses (APP_13500): the mapping imports, then the task create fails

A generated mapping whose name contained '(...)' imported without complaint, but creating its mapping task failed with APP_13500, so the deploy script stopped halfway: the mapping existed and the task did not. Each object type has its own name rules: connections refuse parentheses with APP_10500 ([L-CONN-124](../connections/L-CONN-124.md)), FRS renames refuse them with FRS_082 ([L-MIG-080](../migration/L-MIG-080.md)), and folders refuse a dot ([L-MIG-079](../migration/L-MIG-079.md)). Normalise every generated name to letters, digits, spaces and hyphens before the first import, and check that each task exists after a deploy.

# Evidence

a mapping named with '()' imported, then its task create failed with APP_13500; renamed without parentheses, the task was created and ran (2026-10-28)[^evidence]

[^evidence]: Field evidence
