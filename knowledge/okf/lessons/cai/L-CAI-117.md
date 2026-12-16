---
type: "IDMC Lesson"
title: "Kafka and JMS event sources, listener processes and fault handling can only be authored in the Process Designer"
description: "Recorded with the CAI authoring wall (L-CAI-025) and in the capability map: event sources (Kafka, JMS), listener processes and fault and retry design were taken to be designer-only because nobody had authored them any o…"
tags: ["cai", "wall"]
x-idmc-id: "L-CAI-117"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-116.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Kafka and JMS event sources, listener processes and fault handling can only be authored in the Process Designer

Recorded with the CAI authoring wall ([L-CAI-025](../cai/L-CAI-025.md)) and in the capability map: event sources (Kafka, JMS), listener processes and fault and retry design were taken to be designer-only because nobody had authored them any other way. Kafka and AMQP connections, event-bound processes and catch handlers were authored in import packages and published over REST. Was believed 2026-09-22 to 2026-10-07; overturned by [L-CAI-116](../cai/L-CAI-116.md).

# Evidence

never authored outside the designer before; the authoring probes of 2026-07-25 and 2026-09-22 did not cover event sources[^evidence]

[^evidence]: Field evidence
