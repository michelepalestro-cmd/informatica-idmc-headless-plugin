---
type: "IDMC Lesson"
title: "Build optional query strings in a connector URL with XQuery: skip empty inputs, encode-for-uri, join with &amp;amp;"
description: "For list routes with optional filters (`/public/core/v3/users`, `/roles`, `/userGroups`, `/export/<id>?expand=`) write the url as `{let $p-q := if (empty($q)) then () else concat(\"q=\",encode-for-uri($q)) let $p-limit :=…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-199"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build optional query strings in a connector URL with XQuery: skip empty inputs, encode-for-uri, join with &amp;amp;

For list routes with optional filters (`/public/core/v3/users`, `/roles`, `/userGroups`, `/export/<id>?expand=`) write the url as `{let $p-q := if (empty($q)) then () else concat("q=",encode-for-uri($q)) let $p-limit := if (empty($limit)) then () else concat("limit=",encode-for-uri($limit)) let $ps := ($p-q,$p-limit) return concat(string-join(($base_url,"public/core/v3/users"),"/"),"?",string-join($ps,"&amp;amp;"))}`. Empty inputs drop out, values are URI-encoded (a raw `q=name=='x'` filter would otherwise break), and the separator stays double-escaped as [L-CAI-145](../cai/L-CAI-145.md) requires. The same connector sets `failOnError="false"` on DELETE /public/core/v3/users/<id> and maps the status code instead.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
