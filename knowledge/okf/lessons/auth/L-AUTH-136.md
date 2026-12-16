---
type: "IDMC Lesson"
title: "The v2 login response carries user PII (emails, security question, roles, group creators): allow-list fields, never log it raw"
description: "`POST /ma/api/v2/user/login` returns, besides icSessionId, serverUrl, orgId, orgUuid and id, the user's emails, the security question text, roles[], usergroups[] (with createdBy/updatedBy addresses) and masked password/…"
tags: ["auth", "security", "403"]
x-idmc-id: "L-AUTH-136"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v2 login response carries user PII (emails, security question, roles, group creators): allow-list fields, never log it raw

`POST /ma/api/v2/user/login` returns, besides icSessionId, serverUrl, orgId, orgUuid and id, the user's emails, the security question text, roles[], usergroups[] (with createdBy/updatedBy addresses) and masked password/securityAnswer; there is no org name. A client should extract only the fields it needs (icSessionId, serverUrl, orgUuid, orgId) and drop the rest before any logging, exception message or file write. Treat a non-JSON Content-Type on login as a failure (proxy or SSO page), and never retry a 401/403 login (lockout).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
