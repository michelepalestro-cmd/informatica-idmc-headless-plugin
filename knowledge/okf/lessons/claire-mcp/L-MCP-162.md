---
type: "IDMC Lesson"
title: "OAuth 2.1 (authorization code + PKCE, public client) works end to end headless: create the client over REST, sign in once, exchange the code with no secret, call the MCP server"
description: "1) Create the client: POST hdm:/a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients with {providerType:'IDMC_MCP', grantType:'authorization_code', tokenEndpointAuthMethod:'none', clientName, enabled:true, credentials:{isValidat…"
tags: ["claire-mcp", "recipe", "400", "401"]
x-idmc-id: "L-MCP-162"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-15"}]
stale_after: "2027-04-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# OAuth 2.1 (authorization code + PKCE, public client) works end to end headless: create the client over REST, sign in once, exchange the code with no secret, call the MCP server

1) Create the client: POST hdm:/a2e-mcp-asset-mgmt-svc/api/v1/oauth2clients with {providerType:'IDMC_MCP', grantType:'authorization_code', tokenEndpointAuthMethod:'none', clientName, enabled:true, credentials:{isValidated:false}, redirectUris:[<https URI or http://127.0.0.1:<port>/callback>], scope:['mcp:tools:read'] (a LIST), resources:[<server endpoint URL>], mcpServers:[{id,name,context,serverEndpointUrl,serverPolicy:null}]} -> 201, clientSecret null (a string scope or a missing resources list gives 400 'Failed to read request'). 2) Discovery needs no login: an unauthenticated call to the server returns 401 with WWW-Authenticate resource_metadata; /.well-known/oauth-protected-resource/<path> names the authorization server; <authz>/.well-known/oauth-authorization-server lists authorization_code and refresh_token, PKCE S256 only, auth methods client_secret_post and none, no registration_endpoint. 3) GET <authz>/oauth2/authorize?response_type=code&client_id&redirect_uri&code_challenge(S256)&code_challenge_method=S256&state&scope&resource=<server URL>: the browser is sent through the IDMC sign-in (no consent screen for the admin who owns the client) and back to the redirect URI with code and state. 4) POST <authz>/oauth2/token form-encoded: grant_type=authorization_code, client_id, code, redirect_uri, code_verifier AND resource=<server URL> (without resource: 400 invalid_target 'Requested resource not permitted for this client') -> Bearer access token (about 1 h) plus refresh_token. 5) POST the server URL with Authorization: Bearer: initialize and tools/list answer 200; no token answers 401. 6) grant_type=refresh_token (+ client_id, resource) issues a new access token. 7) DELETE .../oauth2clients/<clientId> (204) and list ?grantType=authorization_code to confirm it is gone.

# Evidence

Proven 2026-12-15 in one org with the plugin's own scripted run (toolkit/lib/idmc_oauth21_e2e.py): client created 201 with no secret, browser sign-in, code returned with matching state, PKCE token exchange, MCP initialize and tools/list on Catalog Discovery with the bearer token (200), the same call without a token 401, refresh grant 200, client deleted 204 and confirmed gone[^evidence]

[^evidence]: Field evidence
