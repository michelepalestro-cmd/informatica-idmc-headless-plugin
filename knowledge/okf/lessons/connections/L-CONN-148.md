---
type: "IDMC Lesson"
title: "Built-in CAI connector descriptors (uuid, plugin, type) for hand-built AI_CONNECTION files"
description: "Exports show these descriptors inside AI_CONNECTION Entry XML: Email `<javaConnector plugin=\"Camel\" type=\"Email\" uuid=\"9a8a03d0-0437-46c4-bedf-70acb4173c1f\" agentOnly=\"false\">`; File `plugin=\"Camel\" type=\"File\" uuid=\"ac…"
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-148"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Built-in CAI connector descriptors (uuid, plugin, type) for hand-built AI_CONNECTION files

Exports show these descriptors inside AI_CONNECTION Entry XML: Email `<javaConnector plugin="Camel" type="Email" uuid="9a8a03d0-0437-46c4-bedf-70acb4173c1f" agentOnly="false">`; File `plugin="Camel" type="File" uuid="ac000300-d9fe-11e4-8830-0800200c9a66" agentOnly="true"`; Amazon SQS `plugin="Camel" type="AWSSQS" uuid="415bc2f8-8e64-4d18-81a9-1e085f953758" agentOnly="true"`; JDBC `plugin="ICS" type="GenericJDBCAdapter" uuid="33ec8fc7-dc6d-4d2e-9f6f-a950669a62d1" agentOnly="true"`; native IICS API `<businessConnector name="ICS_API" uuid="5948d459-e805-42c1-b510-47e0685c1be2" connectorPath="project:/rt.connector/ICS_API/ICS_API_svcDef.xml">`; Salesforce is a `<soaConnector>`. Custom service connectors appear as `<businessConnector>` with the connector's own uuid and guid. Values come from 2020-2021 exports: confirm against a fresh export before relying on them. Refines [L-CAI-116](../cai/L-CAI-116.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
