---
type: "IDMC Lesson"
title: "Return a JSON array as an objectlist: the 'unwrap the object list' output XQuery"
description: "For an action whose reply is a JSON array, declare the output `<field name=\"<X>List\" type=\"objectlist\"><options><option name=\"referenceTo\"><X></option></options><xquery>{ for $child in ./* return element {'<X>'} { $chil…"
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-197"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Return a JSON array as an objectlist: the 'unwrap the object list' output XQuery

For an action whose reply is a JSON array, declare the output `<field name="<X>List" type="objectlist"><options><option name="referenceTo"><X></option></options><xquery>{ for $child in ./* return element {'<X>'} { $child/* } }</xquery></field>`: the converted array arrives as `<_1>`-style children of a root wrapper, and the loop renames each child to the process-object type. Other output mappings seen: `entireResponse="true"` (whole body), `property="<jsonKey>"` (one property), `xmlElement="."` (the root as a reference) and `responseStatusCode="true"`. Picklist inputs list their values as JSON in `<option name="values">[{"value":"A","label":"A"}]</option>`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
