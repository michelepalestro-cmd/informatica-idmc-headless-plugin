---
type: "IDMC Lesson"
title: "securityLog defaults to the last 24 h / 200 rows; actor, actionCategory, objectName and skip need an entryTime range; event codes to alert on"
description: "`GET <baseApiUrl>/public/core/v3/securityLog` (admin role, INFA-SESSION-ID) without q returns only the last 24 hours, at most 200 entries."
tags: ["auth", "fact"]
x-idmc-id: "L-AUTH-135"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# securityLog defaults to the last 24 h / 200 rows; actor, actionCategory, objectName and skip need an entryTime range; event codes to alert on

`GET <baseApiUrl>/public/core/v3/securityLog` (admin role, INFA-SESSION-ID) without q returns only the last 24 hours, at most 200 entries. The vendor syntax separates every clause with ';': `?q=entryTime>="<ISO Z>";entryTime<="<ISO Z>";actor=='<user>'` (window at most 14 days; limit 100-1000). actor, actionCategory, objectName and skip are rejected unless an entryTime range is present. actionCategory: Agent, Authentication, Group, Organization, Organization-Access-Config, Preference, Privilege, Privilege-Category, Role, SAML-Config, Sub-organization, User. actionEvent includes USER_LOGIN, AGENT_LOGIN, LOGOUT, ADMIN_ROLE_ASSIGNED/UNASSIGNED, PASSWORD_RESET/UPDATE, MFA_ENABLED/DISABLED, VERIFY_MFA_FAILURE/SUCCESS, TEMP_ACCESS_ENABLED/DISABLED, ACCESS_ENABLED/DISABLED, USAGE_TYPE_CHANGED, SCIM_TOKEN_EXPIRY_NOTIFICATION, CREATE, UPDATE, DELETE, DISABLE. Refines [L-AUTH-112](../auth/L-AUTH-112.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
