---
type: "IDMC Lesson"
title: "Connector-level connection properties and per-action basic auth in service-connector XML"
description: "Properties the connection must supply are declared in the connector as `<connectionAttributes><connectionAttribute name=\"hostName\" type=\"string\" masked=\"false|true\" required=\"true\" testWith=\"<default>\" description=\"...\"…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-198"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connector-level connection properties and per-action basic auth in service-connector XML

Properties the connection must supply are declared in the connector as `<connectionAttributes><connectionAttribute name="hostName" type="string" masked="false|true" required="true" testWith="<default>" description="..."/></connectionAttributes>` and referenced in bindings as `{$hostName}`; secrets use `masked="true"` and appear in the AI_CONNECTION as `<attribute encrypted="true" name=... value=""/>` (exported empty). Basic auth is a block inside the binding: `<authentication><username>{$username}</username><password>{$password}</password><isExpressionInPassword>true</isExpressionInPassword></authentication>`. Every action also carries `category`, `label`, `forSearch="false"`, `maxRedirects="100"`, `preemptiveAuth="true"`, `responseEncoding`; input types seen are string, int, picklist, multipicklist, reference, boolean, object, objectlist, datetime, date, double, attachment, url and textarea.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
