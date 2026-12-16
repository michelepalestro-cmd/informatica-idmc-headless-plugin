---
type: "IDMC Lesson"
title: "Process inputs must be <parameter> elements; a <field> in <input> fails publish with a bare 'Publish Error'"
description: "Declare process inputs as `<parameter name=\"...\" type=\"string\">` inside `<input>`; outputs and temp fields are `<field>` elements."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-022"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process inputs must be <parameter> elements; a <field> in <input> fails publish with a bare 'Publish Error'

Declare process inputs as `<parameter name="..." type="string">` inside `<input>`; outputs and temp fields are `<field>` elements. A `<field>` inside `<input>` imports fine, but the publish item fails with only "Publish Error". Mark optional inputs with `<options><option name="required">false</option></options>`.

# Evidence

failure isolated by bisecting variant bodies (2026-09-24); optional inputs used in later changes (2026-09-28)[^evidence]

[^evidence]: Field evidence
