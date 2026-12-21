---
type: "IDMC Lesson"
title: "Tableau V3 target in a generated mapping: Overwrite, a .hyper file name, project and data source in both attribute sets, Tableau native types"
description: "Writer attributes, in both the operation and the runtime attribute sets: `targetOperation` = `Overwrite`, `project` = <Tableau project>, `dataSource` = <published data source name>, `extractFileName` = `<name>.hyper`, w…"
tags: ["cdi", "recipe", "TABLEAUV3_10000"]
x-idmc-id: "L-CDI-251"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-21"}]
stale_after: "2027-02-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau V3 target in a generated mapping: Overwrite, a .hyper file name, project and data source in both attribute sets, Tableau native types

Writer attributes, in both the operation and the runtime attribute sets: `targetOperation` = `Overwrite`, `project` = <Tableau project>, `dataSource` = <published data source name>, `extractFileName` = `<name>.hyper`, with `createTarget` true. Field nativeTypes are Tableau's (`text`, `double`, ...). The failures on the way: nativeType `string` -> "The native type system does not support the data type [string] in the native metadata field"; a file name without the extension -> "[FATAL] The name specified for the Extract file must have a .hyper extension."; `Replace` -> "Exception occurred while converting [targetOperation$] value [Replace] to [Parameter]". With an empty workbook name the writer publishes a data source; the session log (`TABLEAUV3_10000`) echoes Target Operation, File name, Project and Data source, then 'Publishing the Extract ... is successful.' Newer evidence: [L-CDI-302](../cdi/L-CDI-302.md), [L-CDI-303](../cdi/L-CDI-303.md).

# Evidence

Each quoted failure was a real run; the corrected task published the data source and a Hyper read-back matched (2026-10-19, 2026-10-21)[^evidence]

[^evidence]: Field evidence
