---
type: "IDMC Lesson"
title: "Validate a big dashboard change with a pruned throwaway workbook before the slow main publish"
description: "Prune the dashboard being changed into its own small workbook, publish it under a '(delete me)' name (about 4 minutes), render it headless, then publish the main workbook (15-20 minutes) and delete the throwaway."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-115"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Validate a big dashboard change with a pruned throwaway workbook before the slow main publish

Prune the dashboard being changed into its own small workbook, publish it under a '(delete me)' name (about 4 minutes), render it headless, then publish the main workbook (15-20 minutes) and delete the throwaway. A publish error or a layout problem shows up in minutes instead of after a full cycle. To audit every tab of a slow workbook, open it once and switch tabs with the Embedding API (`workbook.activateSheetAsync`): one cold start instead of one per tab.

# Evidence

400011 caught by the throwaway; 19 tabs audited in one session[^evidence]

[^evidence]: Field evidence
