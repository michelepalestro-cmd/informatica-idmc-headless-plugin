---
type: "IDMC Lesson"
title: "IMF content: transformation classes, $$classInfo, adapters, link rules, type map"
description: "- **Structure.** The IMF has `content` = a `Template` (`$$class`, `documentType:\"MAPPING\"`, `name`, `links:[TmplLink]`, `transformations:[...]`) and `metadata.$$classInfo` = `{<n>: \"com.informatica.metadata.template...<…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-035"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IMF content: transformation classes, $$classInfo, adapters, link rules, type map

- **Structure.** The IMF has `content` = a `Template` (`$$class`, `documentType:"MAPPING"`, `name`, `links:[TmplLink]`, `transformations:[...]`) and `metadata.$$classInfo` = `{<n>: "com.informatica.metadata.template...<Class>"}`. Every object carries `$$ID` and `$$class`; references are `{"##ID","$$class"}`. - **Transformations.** `TmplSource`/`TmplTarget` each carry a `BaseAdapter` (`connectionId:"saas:@<conn frsGuid>"`, `objectType` `QUERY` or `SINGLE`, a `DataObject` with `BaseAdapterField`s, `ReadOptions`/`WriteOptions`, `oprRuntimeAttributes`). The others are `TmplExpression` (OUTPUT/VARIABLE fields), `TmplRouter` (`GroupFilterCondition`s), `TmplFilter`, `TmplJoiner` (`JoinCondition`s, `joinType`), `TmplAggregator` (group-by fields) and `TmplSorter` (`SortEntry`s). - **Groups and links.** Groups hold ports. `TmplAllRule` passes every field through; `TmplNameRule` entries select or rename fields on a link. - **Type map.** Platform types come from `smd:com.informatica.metadata.seed.platform.Platform.typesystem/<string|bigint|decimal|double|date/time>`.

# Evidence

proven node types ran; exemplars harvested from real mappings[^evidence]

[^evidence]: Field evidence
