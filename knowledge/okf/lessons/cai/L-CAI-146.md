---
type: "IDMC Lesson"
title: "Call database PL/SQL APIs from CAI through the database's REST layer (Oracle REST Data Services)"
description: "When no JDBC route publishes (L-CAI-139), run Oracle REST Data Services next to the database, listening only on localhost of the agent host, and give each PL/SQL API a handler in one REST module: a POST handler whose PL…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-146"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Call database PL/SQL APIs from CAI through the database's REST layer (Oracle REST Data Services)

When no JDBC route publishes ([L-CAI-139](../cai/L-CAI-139.md)), run Oracle REST Data Services next to the database, listening only on localhost of the agent host, and give each PL/SQL API a handler in one REST module: a POST handler whose PL/SQL block reads the request with `JSON_OBJECT_T.parse(:body_text)`, calls the procedure and prints the OUT values as JSON. A CAI REST service connector then has one action per handler and runs on the agent next to the database. ORDS needs its own JVM: in a systemd unit quote the whole `Environment="_JAVA_OPTIONS=-Xms128m -Xmx512m"`, because unquoted the second option is dropped, the heap is sized from the host's memory and a memory cap kills the service. Measured: an idle queue-polling process made 25 calls in 50 s; a record sent by a CAI subscriber through a handler was in the database 1.2-1.7 s after it was published to Kafka.

# Evidence

a module of 8 handlers called by 6 processes; 25 idle polls in 50 s; 4 of 4 records applied 1.2-1.7 s after the publish (2026-10-09)[^evidence]

[^evidence]: Field evidence
