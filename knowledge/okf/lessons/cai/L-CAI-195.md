---
type: "IDMC Lesson"
title: "Call a SOAP service from a REST service connector: SOAPAction header, XML envelope body, simplifyXml output"
description: "Without a WSDL connection, bind `POST <endpoint>.asmx` with `Content-Type: text/xml; charset=utf-8` in an abstract base action, and in each child add the header `SOAPAction: \"<namespace>/<operation>\"` and a literal body…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-195"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Call a SOAP service from a REST service connector: SOAPAction header, XML envelope body, simplifyXml output

Without a WSDL connection, bind `POST <endpoint>.asmx` with `Content-Type: text/xml; charset=utf-8` in an abstract base action, and in each child add the header `SOAPAction: "<namespace>/<operation>"` and a literal body holding the escaped `<soap:Envelope>` with values injected as `{$req/field/text()}`. Map the reply with an output field whose `<xquery>{util:simplifyXml(//*[local-name()='<operation>Response'])}</xquery>` strips namespaces and envelope. The vendor registry has 260 such outputs.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
