---
type: "IDMC Lesson"
title: "Kafka and AMQP (JMS) listener connections author headless in an import package: the Camel javaConnector values and the consumer and producer elements"
description: "An AI_CONNECTION for Kafka or for AMQP is authored from scratch like any other package asset (L-CAI-020) and published over REST to a Secure Agent's Process Server."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-116"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Kafka and AMQP (JMS) listener connections author headless in an import package: the Camel javaConnector values and the consumer and producer elements

An AI_CONNECTION for Kafka or for AMQP is authored from scratch like any other package asset ([L-CAI-020](../cai/L-CAI-020.md)) and published over REST to a Secure Agent's Process Server. Kafka: `<agent><agent name></agent>`; attributes `kafkaHost`, `kafkaPort`, `additionalBrokers`, `otherAttributesCommon`, `Use SSL` and `Use SASL`; `<consumers><consumer name="<eventSource>" typeName="KafkaConsumer" enabled="true|false">` with `loadBalance`, `topic`, `groupId`, `contentFormat` (TEXT, XML or JSON), `simplifyContent` and `otherAttributesProducerConsumer`; `<producers><producer name="<eventTarget>" typeName="KafkaProducer">` with `topic`, `groupId`, `contentFormat` and `otherAttributesProducerConsumer`; then `<javaConnector xmlns="http://schemas.informatica.com/appmodules/screenflow/2014/04/avosConnectors.xsd" plugin="Camel" type="KAFKA" uuid="c5d3f9bc-95ba-48e6-99df-5bca133b44b3" name="KAFKA" agentOnly="true"/>`. AMQP 1.0 (a JMS broker such as ActiveMQ Artemis): `type="AMQP"` and `uuid="59b13626-0180-4d48-a749-38f8f33f7b18"`, attributes `User Name`, `Password`, `Virtual Host`, `Host`, `Port`, `Use SSL` and `Query Parameters`, and a consumer `typeName="AMQP Source"` with `Destination Type` (queue), `Destination`, `Payload Format` (Xml, Json, Text or Binary), `Objectlist Field Name`, `Dead Letter Queue Name`, `Custom Message ID`, `Enable Load Balancing` and `Other Attributes`. `plugin="Camel"` is what the agent's connector search renders for the provider type 'Event-Connectors'. Other Attributes take Camel endpoint option names joined with `&` (consumers: `autoOffsetReset`, `consumersCount`, `maxPollRecords`, `maxPollIntervalMs`, `autoCommitIntervalMs`; producers: `requestRequiredAcks`, `enableIdempotence`, `retries`, `maxInFlightRequest`, `maxRequestSize`). The AMQP connector uses the agent's bundled Qpid JMS client: SASL PLAIN against the broker worked with no extra jars and no agent restart. Kafka was proven over PLAINTEXT; Kafka SSL and SASL are untested. Supersedes [L-CAI-117](../cai/L-CAI-117.md).

# Evidence

Kafka probe connection published, consumers subscribed and records dispatched (2026-10-08); AMQP probe connected with SASL PLAIN and dispatched 2 TextMessages (2026-10-08); 2 Kafka and 1 AMQP production connections published and consuming for hours (2026-10-08)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-117](../cai/L-CAI-117.md)
