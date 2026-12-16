---
type: "IDMC Lesson"
title: "Snowflake key-pair connection headless: instanceName is the metadata type, and the key file lives on the agent host"
description: "Create body: type TOOLKIT_CCI, instanceName 'Snowflake Cloud Data Warehouse V2' (the type field of GET /api/v2/connector/metadata)."
tags: ["connections", "recipe", "400", "403"]
x-idmc-id: "L-CONN-092"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake key-pair connection headless: instanceName is the metadata type, and the key file lives on the agent host

Create body: type TOOLKIT_CCI, instanceName 'Snowflake Cloud Data Warehouse V2' (the type field of GET /api/v2/connector/metadata). The Administrator label 'Snowflake Data Cloud' returns 403 'There is no connector with type= Snowflake Data Cloud'. connParams: authentication = KeyPair (the newest adapter's valid list is Standard, AuthorizationCode, KeyPair, ClientCredentials, Programmatic Access Token), user, account (the org-account identifier ORGNAME-ACCOUNTNAME, no .snowflakecomputing.com), warehouse (mandatory), role, privateKeyFile = an absolute path ON THE SECURE AGENT HOST, privateKeyFilePwd only for an encrypted key, additionalparam = db=<DB>&schema=<SCHEMA> for defaults. IDMC stores only the path, so copy the unencrypted PKCS#8 .p8 to the agent host first, owned by the agent's OS user with mode 400 in a 700 folder; a host-local key never passes through IDMC. Pair it with a Snowflake TYPE=SERVICE user holding RSA_PUBLIC_KEY (no password). GET /api/v2/connection/test/<id> then answers 200 'The test for this connection was successful.', and the read-back shows authentication KeyPair and the stored path.

# Evidence

One create (200) + two tests (200 success) on a Linux Secure Agent, adapter metadata version 52000872, Snowflake trial account on AWS (2026-10-06)[^evidence]

[^evidence]: Field evidence
