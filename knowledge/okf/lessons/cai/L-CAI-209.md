---
type: "IDMC Lesson"
title: "Send e-mail from a process: Email connection action sendEmailService with an EmailTaskInput"
description: "An Email connection (Camel Email connector; attributes hostName, port, security, Authentication, username, password (encrypted), fromAddress, connectionTimeout, testToAddress) exposes `<serviceName><connection>:sendEmai…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-209"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send e-mail from a process: Email connection action sendEmailService with an EmailTaskInput

An Email connection (Camel Email connector; attributes hostName, port, security, Authentication, username, password (encrypted), fromAddress, connectionTimeout, testToAddress) exposes `<serviceName><connection>:sendEmailService</serviceName>` with one input `emailTaskInput` of type `<connection>:EmailTaskInput`. Build it as `<EmailTaskInput>{for $e in tokenize($to,',') return <to>{$e}</to>}{...<cc>..}{...<bcc>..}<subject>..</subject><contentType>text/html</contentType><body>{util:toXML($htmlBody)}</body></EmailTaskInput>`: one element per recipient, the HTML serialized with util:toXML. A connection runs where its Run On says, so keep one Email connection per agent group plus one for the Cloud Server.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
