---
type: "IDMC Lesson"
title: "A validation rule listed on a business entity does nothing until it has a provider mapping and a place in an objective group"
description: "On an org with the version 2 enrichment service, `options.validationConfiguration.dqRuleAssociations` on the entity is not what runs."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-147"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A validation rule listed on a business entity does nothing until it has a provider mapping and a place in an objective group

On an org with the version 2 enrichment service, `options.validationConfiguration.dqRuleAssociations` on the entity is not what runs. Each check needs its own `enrichmentProviderMapping` (with `Severity`, `downgradeTrustScores`, `validationErrorMessages`) and an execution block in an `enrichmentScenarioGroup` whose triggers include INGRESS_SYNC and API_SYNC. A package import creates both (group `<entity>_default_migration_scenario_group`); an entity saved straight through `/metadata/api/v2/objects/businessEntity` gets neither, and every record then reports `validation: PASSED`. Fix: read the group and mappings of an imported entity, rename them to yours and POST them. With Severity ERROR the API refuses a bad record (400), bulk ingress loads it as FAILED, and the trust downgrade lets another source win. Test with records broken on purpose, one per rule.

# Evidence

12 planted faults: 0 caught before, 9 after; bad value kept in 8 of 12 two-source pairs before, 1 of 12 after (2026-12-24)[^evidence]

[^evidence]: Field evidence
