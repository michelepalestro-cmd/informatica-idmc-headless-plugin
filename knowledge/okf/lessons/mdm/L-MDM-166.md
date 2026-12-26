---
type: "IDMC Lesson"
title: "A survivorship rule goes before source ranking and before a quality downgrade, so a bad value can win a minimum or maximum"
description: "Documented order for picking a winner: survivorship rule on the field, source ranking, the source's last update date, last update in MDM, newest record in MDM; each step is used only when the one before is a tie."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-166"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A survivorship rule goes before source ranking and before a quality downgrade, so a bad value can win a minimum or maximum

Documented order for picking a winner: survivorship rule on the field, source ranking, the source's last update date, last update in MDM, newest record in MDM; each step is used only when the one before is a tie. The only rule types are decay, maximum and minimum, and they take precedence over a trust score lowered by a data quality rule. So a check that fails a year of 0 does not stop that 0 from winning a minimum rule: use a check with ranking on such fields, or refuse the value before the load. Send the source's own update date, or load order decides between equal ranks. Edits made by a person survive only when the source Informatica Customer 360 is ranked first. Refines [L-MDM-143](../mdm/L-MDM-143.md).

# Evidence

Business 360 help, Configure Survivorship: order of execution, rule types, rules and guidelines (read 26 December 2026) [doc]; not tried in an org[^evidence]

[^evidence]: Field evidence
