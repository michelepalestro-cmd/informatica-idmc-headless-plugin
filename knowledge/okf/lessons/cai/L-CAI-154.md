---
type: "IDMC Lesson"
title: "Read a Salesforce file's bytes into a CAI process as base64: SOAP retrieve of ContentVersion.VersionData"
description: "A CAI process cannot use the REST file download: `GET /services/data/v<nn>/sobjects/ContentVersion/<id>/VersionData` returns raw binary, not text."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-154"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read a Salesforce file's bytes into a CAI process as base64: SOAP retrieve of ContentVersion.VersionData

A CAI process cannot use the REST file download: `GET /services/data/v<nn>/sobjects/ContentVersion/<id>/VersionData` returns raw binary, not text. The SOAP API returns the same field as base64 text. Add a service-connector REST action `POST {$instance_url}/services/Soap/u/64.0` with headers `Content-Type: text/xml; charset=UTF-8`, `SOAPAction: ""` and `Accept-Encoding: identity`, and this body: `<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:urn="urn:partner.soap.sforce.com"><soapenv:Header><urn:SessionHeader><urn:sessionId>{$access_token}</urn:sessionId></urn:SessionHeader></soapenv:Header><soapenv:Body><urn:retrieve><urn:fieldList>VersionData,Checksum,Title,PathOnClient,VersionNumber</urn:fieldList><urn:sObjectType>ContentVersion</urn:sObjectType><urn:ids>{$cv}</urn:ids></urn:retrieve></soapenv:Body></soapenv:Envelope>`. The OAuth access token from a REST client-credentials grant works as the SOAP sessionId. Take each value with `substring-before(substring-after($response, 'VersionData>'), '<')`: the namespace prefix does not matter, and base64 holds no '<'. `Checksum` is the version's MD5, so compare it before you attach a copy again, and a re-run makes no duplicate version. Attaching a new version stays on REST: `POST /services/data/v<nn>/sobjects/ContentVersion` with ContentDocumentId, Title, PathOnClient, ReasonForChange and VersionData (base64) answers 201. Keep files under the Cloud Server's 5 MB payload limit ([L-CAI-051](../cai/L-CAI-051.md)).

# Evidence

A 15-page PDF read by SOAP retrieve on every run and written to two file stores byte-identical (MD5); new versions attached by REST with 201 (2026-10-26)[^evidence]

[^evidence]: Field evidence
