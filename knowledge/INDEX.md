# Index of everything in this repository

**Answers:** What is in this plugin (3134 files), where does each thing live, and which file do I open for a given question? One line per file or blueprint folder, taken from the files themselves.

**Read when:** you are new to the repo, you cannot find where something is documented, or you are about to add a file and want to know where it belongs.

**Key rules:**
- This file is generated: `python3 toolkit/tools/build_index.py` rewrites it and CI runs it with `--check`. Fix a description in the file it describes (its `**Answers:**` line), never here.
- Search the lessons before anything else: `grep -i "<error or thing>" knowledge/lessons/lessons.jsonl`.
- Paths below are from the plugin root; links work from this file.

**Related:** [KB README](README.md) · [Start here](00-start-here/README.md) · [Rules](RULES.md) · [Lessons](lessons/README.md)

## 1. The layers

| Layer | Path | What it is | Open it when |
|---|---|---|---|
| Plugin metadata | `.claude-plugin/`, `README.md`, `LICENSE`, `.github/` | install manifest, public README, CI, changelog | installing, releasing, reading what changed |
| Slash commands | `commands/` | guided workflows (connect, connect-mcp, new-pipeline, fix-error, ...) | you want a guided run |
| Skills | `skills/` | the routing skill `informatica-idmc-headless` plus one skill per area | Claude loads them on its own; read one to see its rules |
| Knowledge base | `knowledge/` | job folders `00`-`14`, rules, lessons, reference library | you need the how, the why or the evidence |
| Toolkit | `toolkit/` | Python library, mapping generator, demo blueprints, tests, setup | you need code to run |

## 2. Find it by question

| Question | Open |
|---|---|
| Does it support **OAuth 2.1**? Which MCP credential do I use? | [`knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md`](<../knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md>) §1 table, §6.1 (OAuth 2.1 public client); short answer in `knowledge/11-mcp-claire/README.md` |
| I want to do X: which command, guide and tool? | [`knowledge/00-start-here/README.md`](<../knowledge/00-start-here/README.md>) |
| First hour with IDMC and Claude | [`knowledge/00-start-here/10-quick-start-your-first-hour-with-idmc-and-claude.md`](<../knowledge/00-start-here/10-quick-start-your-first-hour-with-idmc-and-claude.md>) |
| Can IDMC do X without the UI? | [`knowledge/00-start-here/03-capability-map.md`](<../knowledge/00-start-here/03-capability-map.md>) |
| A call failed (401, 403, 404, 405, 500, zero-byte 200) | [`knowledge/00-start-here/04-error-triage.md`](<../knowledge/00-start-here/04-error-triage.md>) and `knowledge/lessons/error-index.md` |
| What does this term mean? | [`knowledge/00-start-here/05-glossary.md`](<../knowledge/00-start-here/05-glossary.md>) |
| Every endpoint and verb | `knowledge/reference/` start at its README |
| What a lesson id means / the full list | [`knowledge/lessons/README.md`](<../knowledge/lessons/README.md>) and `knowledge/lessons/lessons.jsonl` |
| What belief was overturned | [`knowledge/lessons/overturned-beliefs.md`](<../knowledge/lessons/overturned-beliefs.md>) |
| Rules every session follows | [`knowledge/RULES.md`](<../knowledge/RULES.md>) |
| Install, connect, fix a login | [`knowledge/00-start-here/11-setup-and-login.md`](<../knowledge/00-start-here/11-setup-and-login.md>) |
| Rebuild a demo (CDC, CDI, CAI, DQ, catalog) | `toolkit/demos/` start at `BLUEPRINT_CONVENTIONS.md` |
| Save a lesson | [`commands/save-lesson.md`](<../commands/save-lesson.md>) |

## 3. Plugin metadata and commands

| File | What it is |
|---|---|
| [`README.md`](<../README.md>) | In Claude Code, run these two commands one at a time: |
| [`LICENSE`](<../LICENSE>) | File |
| [`.claude-plugin/plugin.json`](<../.claude-plugin/plugin.json>) | The Informatica IDMC / IICS co-pilot for Claude: understand, deploy, optimize and run IDMC headless (Secure Agent, CDI, CDC, CAI, data quality, governance, MDM, MCP, IPU), with 2,300+ field… |
| [`.claude-plugin/marketplace.json`](<../.claude-plugin/marketplace.json>) | Informatica IDMC Headless Plugin: run Informatica IDMC / IICS from Claude Code without the UI |
| [`.github/CHANGELOG.md`](<../.github/CHANGELOG.md>) | Releases of the informatica-idmc-headless plugin. The knowledge base's own history is in knowledge/reference/kb-changelog.md. |
| [`commands/add-dq.md`](<../commands/add-dq.md>) | Profile a table, propose data quality rules, and put them into the pipeline with scores |
| [`commands/catalog.md`](<../commands/catalog.md>) | Scan a source into the catalog (CDGC), link glossary terms, and show lineage |
| [`commands/clean-data.md`](<../commands/clean-data.md>) | Clean a large table with IDMC mappings (standardize, match duplicates, decide survivors) into a stage table, proven against a SQL twin |
| [`commands/connect-mcp.md`](<../commands/connect-mcp.md>) | Turn your org's Informatica MCP servers into Claude Code tools (a scoped OAuth client, read-only by default), and test them |
| [`commands/connect.md`](<../commands/connect.md>) | Connect Claude to your IDMC org (login file outside the plugin) and prove which org it is |
| [`commands/control-tower.md`](<../commands/control-tower.md>) | Open the Control Tower: a live local dashboard of what the agent is doing in IDMC and why |
| [`commands/fix-error.md`](<../commands/fix-error.md>) | Diagnose an IDMC error: lessons first, then triage in your org |
| [`commands/health-check.md`](<../commands/health-check.md>) | Read-only daily health check of your IDMC org: failed and 0-row runs, agents, connections, job-cap burn, projects |
| [`commands/ipu-report.md`](<../commands/ipu-report.md>) | Report IPU consumption and job usage for a period, by service and project, with the biggest savings |
| [`commands/local-import-clean.md`](<../commands/local-import-clean.md>) | Demo: a CRM file on this PC -> local Secure Agent -> IDMC cleaning -> Salesforce, live in the Control Tower |
| [`commands/new-pipeline.md`](<../commands/new-pipeline.md>) | Plan, build, run and prove an IDMC pipeline on the systems you name |
| [`commands/okf.md`](<../commands/okf.md>) | Look up IDMC lessons and guides in the OKF knowledge bundle: trust tier, freshness, evidence |
| [`commands/optimize.md`](<../commands/optimize.md>) | Find why an IDMC pipeline is slow or costly and propose measured fixes (concurrency, fan-out, job budget, IPU) |
| [`commands/promote.md`](<../commands/promote.md>) | Promote IDMC assets between orgs or environments (dev -> test -> prod) with export, edit, import and validation |
| [`commands/save-lesson.md`](<../commands/save-lesson.md>) | Save something you learned about IDMC as a reusable lesson on your machine |
| [`commands/switch-org.md`](<../commands/switch-org.md>) | Switch Claude Desktop between IDMC orgs (one Python MCP bridge, saved sign-in per org), list orgs, sign in, or add an org |
| [`commands/tune-agent.md`](<../commands/tune-agent.md>) | Review a Secure Agent's health and sizing, then recommend (and on your yes apply) tuning |

CI and templates: `.github/workflows/codeql.yml`, `.github/workflows/secret-scan.yml`, `.github/workflows/security-scan.yml`, `.github/workflows/tests.yml`, `.github/ISSUE_TEMPLATE/bug-report.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/share-a-lesson.yml`.

## 4. Skills

| Skill | What it is |
|---|---|
| [`skills/idmc-cai/SKILL.md`](<../skills/idmc-cai/SKILL.md>) | Use for Informatica IDMC Cloud Application Integration: author, publish, unpublish and invoke CAI processes, service and app connections (e.g. Salesforce OAuth), Process Server on a Secure… |
| [`skills/idmc-cdc/SKILL.md`](<../skills/idmc-cdc/SKILL.md>) | Use for Informatica IDMC Database Ingestion / Mass Ingestion and change data capture (CDC): create, deploy, run, stop and monitor DBMI tasks headless, CDC from PostgreSQL or other databases… |
| [`skills/idmc-cdi/SKILL.md`](<../skills/idmc-cdi/SKILL.md>) | Use for Informatica IDMC Cloud Data Integration: build mappings headless (the mapping generator), mapping tasks, taskflows and schedules, run and monitor jobs, change live pipelines safely,… |
| [`skills/idmc-claire-mcp/SKILL.md`](<../skills/idmc-claire-mcp/SKILL.md>) | Use for Informatica IDMC CLAIRE GPT and managed MCP servers: turn the org's MCP servers into Claude Code tools (/informatica-idmc-headless:connect-mcp and the plugin's read-only-by-default… |
| [`skills/idmc-connections/SKILL.md`](<../skills/idmc-connections/SKILL.md>) | Use for Informatica IDMC connections to any database, warehouse, cloud store, file system or application (Snowflake, BigQuery, Databricks, PostgreSQL, Oracle, SQL Server, JDBC, Salesforce,… |
| [`skills/idmc-data-quality/SKILL.md`](<../skills/idmc-data-quality/SKILL.md>) | Use for Informatica IDMC Data Quality and profiling: profile a table, suggest and build DQ rule specifications, cleanse/parse/dictionary/deduplicate assets, run rules inside CDI pipelines,… |
| [`skills/idmc-deploy/SKILL.md`](<../skills/idmc-deploy/SKILL.md>) | Use to deploy or promote Informatica IDMC assets between orgs or environments (dev to test to prod), export/import packages with the v3 migration API, edit packages safely, run an org-to-or… |
| [`skills/idmc-governance/SKILL.md`](<../skills/idmc-governance/SKILL.md>) | Use for Informatica IDMC Cloud Data Governance and Catalog (CDGC): create and scan catalog sources, glossary domains and terms, links and classifications, search, lineage and the data marke… |
| [`skills/idmc-ipu/SKILL.md`](<../skills/idmc-ipu/SKILL.md>) | Use for Informatica IDMC IPU and cost questions: how IPUs are metered, consumption exports and reports, entitlement and licences, monthly job caps, and estimating or reducing IPU use of a p… |
| [`skills/idmc-mdm/SKILL.md`](<../skills/idmc-mdm/SKILL.md>) | Use for Informatica IDMC MDM SaaS / Business 360: model business entities, match and merge rules, ingest, search, export and clean up records, golden records, and mastering a table end to e… |
| [`skills/idmc-secure-agent/SKILL.md`](<../skills/idmc-secure-agent/SKILL.md>) | Use for Informatica IDMC Secure Agent and runtime environment work: install or register an agent headless, run it as a service, size and tune it (memory, heap, DTM pool, two agents on a hos… |
| [`skills/idmc-sql-python/SKILL.md`](<../skills/idmc-sql-python/SKILL.md>) | Use to turn SQL or Python data code into Informatica IDMC: a script, notebook, stored procedure, pandas/PySpark job or dbt model rebuilt as CDI mappings, Data Quality rule specifications, o… |
| [`skills/informatica-idmc-headless/SKILL.md`](<../skills/informatica-idmc-headless/SKILL.md>) | Use when working with Informatica IDMC / IICS without its UI, or planning, deploying, optimizing or troubleshooting IDMC - REST or MCP calls to CDI, CAI, CDQ, CDGC, MDM, DBMI/CDC, Secure Ag… |

## 5. Knowledge base

Entry files:

| File | What it is |
|---|---|
| [`knowledge/README.md`](<../knowledge/README.md>) | What is this knowledge base, how should a Claude session read it, how do its placeholders map onto your own IDMC org, which safety rules apply to every session, and where is each kind of qu… |
| [`knowledge/RULES.md`](<../knowledge/RULES.md>) | Paths in inline code are relative to the plugin root. The plugin holds the knowledge base (topic folders 00-14 under knowledge/), the lessons (knowledge/lessons/), the skills and commands,… |

### `00-start-here`

| File | What it is |
|---|---|
| [`knowledge/00-start-here/01-how-to-use-this-kb.md`](<../knowledge/00-start-here/01-how-to-use-this-kb.md>) | What is this KB and what is it not? In which order should a Claude session read it? Which doc answers my task? How do I map its placeholders onto my own org? Which safety rules apply to eve… |
| [`knowledge/00-start-here/02-the-laws-of-headless-idmc.md`](<../knowledge/00-start-here/02-the-laws-of-headless-idmc.md>) | Which rules most change the outcome when Claude drives IDMC without its UI, why each one holds, and how to prove you obeyed it. |
| [`knowledge/00-start-here/03-capability-map.md`](<../knowledge/00-start-here/03-capability-map.md>) | Can I do X without the UI? With which route, on which host, proven when, and which doc and lessons say so? Which layer (IDMC or an API gateway) should own an integration edge? |
| [`knowledge/00-start-here/04-error-triage.md`](<../knowledge/00-start-here/04-error-triage.md>) | What does this IDMC error code, status or message really mean, what is the fix, and which doc explains it? |
| [`knowledge/00-start-here/05-glossary.md`](<../knowledge/00-start-here/05-glossary.md>) | What does an IDMC term, acronym, object type, header or id shape mean, or one of this KB's own words, and which doc explains it? |
| [`knowledge/00-start-here/07-end-to-end-playbook-deploy-and-operate-idmc-with-claude.md`](<../knowledge/00-start-here/07-end-to-end-playbook-deploy-and-operate-idmc-with-claude.md>) | In what order does a team and its Claude sessions take IDMC from an empty org to running, governed pipelines, and then operate them: the org and its users, a Secure Agent on a cloud VM, con… |
| [`knowledge/00-start-here/08-new-pipeline-milestones-any-source-any-target.md`](<../knowledge/00-start-here/08-new-pipeline-milestones-any-source-any-target.md>) | I need a new data pipeline in IDMC. In what order do I work, what must be true before I move on, and how do I use this KB when my source, target or connector is one the KB has never seen? |
| [`knowledge/00-start-here/09-what-went-wrong-production-deployment-post-mortem.md`](<../knowledge/00-start-here/09-what-went-wrong-production-deployment-post-mortem.md>) | What went wrong when IDMC was deployed onto a large, live production data platform, and which check would have caught each problem before it cost a night, a run or a customer-visible number? |
| [`knowledge/00-start-here/10-quick-start-your-first-hour-with-idmc-and-claude.md`](<../knowledge/00-start-here/10-quick-start-your-first-hour-with-idmc-and-claude.md>) | What do I do in my first hour, what do I ask Claude, and which lessons trip up almost every new user? |
| [`knowledge/00-start-here/11-setup-and-login.md`](<../knowledge/00-start-here/11-setup-and-login.md>) | How do I install the plugin, connect it to my IDMC org, fix a login that fails, update or remove it, and keep my password safe? |
| [`knowledge/00-start-here/12-run-it-in-production.md`](<../knowledge/00-start-here/12-run-it-in-production.md>) | How do I find out that a job failed? What should I check every day? A job failed at 2am: what now? How do I handle agent upgrades, schedule owners, secret rotation and backups? |
| [`knowledge/00-start-here/README.md`](<../knowledge/00-start-here/README.md>) | Pick the job, open its cheat sheet, and you have what works, what does not, the fastest safe path and the traps that cost other people days. Every cheat sheet cites its lessons (L-<AREA>-##… |

### `01-login-and-orgs`

| File | What it is |
|---|---|
| [`knowledge/01-login-and-orgs/01-pods-hosts-service-planes.md`](<../knowledge/01-login-and-orgs/01-pods-hosts-service-planes.md>) | Which host and which header does each IDMC API need? How do I build every host from the login answer? Why does a call answer 404, 401, an HTML page or an empty 200? |
| [`knowledge/01-login-and-orgs/02-login-sessions-tokens.md`](<../knowledge/01-login-and-orgs/02-login-sessions-tokens.md>) | Which login do I call, and which session goes in which header? How do I mint a JWT? How long do sessions live, and how do I cache them? How do accounts get locked, and how do I avoid and re… |
| [`knowledge/01-login-and-orgs/03-identify-the-org-before-you-write.md`](<../knowledge/01-login-and-orgs/03-identify-the-org-before-you-write.md>) | Which org am I in, and how do I prove it before a write? What are the two org id shapes and which one does each API want? How do sub-orgs, parents and shared orgs change what I can see and… |
| [`knowledge/01-login-and-orgs/04-users-roles-permissions.md`](<../knowledge/01-login-and-orgs/04-users-roles-permissions.md>) | How do I create, delete and change users, groups and role bindings headless? Which roles does an automation login need? What do permission errors really mean? How do I tell what an org is e… |
| [`knowledge/01-login-and-orgs/README.md`](<../knowledge/01-login-and-orgs/README.md>) | Logging in to IDMC headless, picking the right host and header for every call, proving which org you are in before any write, and managing users, roles and entitlement reads; it applies at… |
| [`knowledge/01-login-and-orgs/lessons.md`](<../knowledge/01-login-and-orgs/lessons.md>) | Related: Pods, Hosts & Service Planes · Login, Sessions & Tokens · Identify the Org Before You Write · Users, Roles & Permissions |

### `02-secure-agent`

| File | What it is |
|---|---|
| [`knowledge/02-secure-agent/01-secure-agent-install-run-tune.md`](<../knowledge/02-secure-agent/01-secure-agent-install-run-tune.md>) | How do I install, register and supervise a Secure Agent without the UI? How big must its host be? How do I change engine settings (DTM heap, DTM pool) so that they survive upgrades? How do… |
| [`knowledge/02-secure-agent/02-runtime-environments-services-connectors.md`](<../knowledge/02-secure-agent/02-runtime-environments-services-connectors.md>) | Which kind of runtime environment should run a task? What is really deployed on an agent? How do I select services and connectors headless, what does each selection pull in, and what does e… |
| [`knowledge/02-secure-agent/README.md`](<../knowledge/02-secure-agent/README.md>) | Installing, registering, supervising, sizing and tuning a Secure Agent, and choosing the services and connectors its runtime environment runs; it applies whenever work must reach a private… |
| [`knowledge/02-secure-agent/lessons.md`](<../knowledge/02-secure-agent/lessons.md>) | Every lesson is generic (placeholders <pod>, <domain>, <serverUrl>, <agent_home>, <reId>, <agentId>, <connId>, <orgIdV3>). Where a lesson came from a proof in one org or pod, re-test it in… |

### `03-connections`

| File | What it is |
|---|---|
| [`knowledge/03-connections/01-connections-create-test-update-delete.md`](<../knowledge/03-connections/01-connections-create-test-update-delete.md>) | How do I create, test, update and delete a connection over REST? Which body shape does a connector want? What does a passing test prove, and what does not? Where can a connection run? |
| [`knowledge/03-connections/02-connector-notes-bigquery-postgresql-salesforce-jdbc-flat-file.md`](<../knowledge/03-connections/02-connector-notes-bigquery-postgresql-salesforce-jdbc-flat-file.md>) | Which field names, key formats, object paths and driver locations does each connector need? Which connector traps silently lose data (truncation, ignored truncates, a failed read that empti… |
| [`knowledge/03-connections/03-troubleshooting-the-four-gates.md`](<../knowledge/03-connections/03-troubleshooting-the-four-gates.md>) | Why does a connection test or a job fail on a Secure Agent, and in which order do I check? What does each agent, engine, adapter, driver and host signature really mean? |
| [`knowledge/03-connections/README.md`](<../knowledge/03-connections/README.md>) | Creating, testing, updating, rebinding and deleting IDMC connections over the v2 REST plane, and diagnosing why a test or run fails; it applies to every source or target the user names, and… |
| [`knowledge/03-connections/lessons.md`](<../knowledge/03-connections/lessons.md>) | Every lesson is generic (placeholders <pod>, <domain>, <serverUrl>, <agent_home>, <reId>, <agentId>, <connId>, <orgIdV3>). Where a lesson came from a proof in one org or pod, re-test it in… |

### `04-mappings`

| File | What it is |
|---|---|
| [`knowledge/04-mappings/00-mapping-fast-path-read-this-first.md`](<../knowledge/04-mappings/00-mapping-fast-path-read-this-first.md>) | How to build, deploy, run and check a CDI mapping headless in about ten commands, with the exact spec settings per connector proven so far (Snowflake, Databricks, Salesforce, SharePoint Onl… |
| [`knowledge/04-mappings/01-cdi-object-model.md`](<../knowledge/04-mappings/01-cdi-object-model.md>) | What a mapping, mapping task, linear and advanced taskflow and schedule are; which object owns connections, fields, write options and schedules; how v2 ids and v3/FRS GUIDs map to each othe… |
| [`knowledge/04-mappings/02-how-claude-builds-mappings-headless.md`](<../knowledge/04-mappings/02-how-claude-builds-mappings-headless.md>) | Which of the five headless routes to use for a mapping or mapping task; how to clone a task, package-clone a mapping or generate one as IMF JSON; which transformations and adapters the gene… |
| [`knowledge/04-mappings/03-mapping-tasks-create-update-run-monitor.md`](<../knowledge/04-mappings/03-mapping-tasks-create-update-run-monitor.md>) | How to create, update (POST, no PUT), run, monitor and delete a mapping task over v2; which $Source$/$Target$ keys matter; how write modes and truncation behave per connector; how to read a… |
| [`knowledge/04-mappings/04-the-pipeline-generation-pattern.md`](<../knowledge/04-mappings/04-the-pipeline-generation-pattern.md>) | How to generate a whole CDI pipeline from SQL files and a spec: inputs, layering and naming, the idempotent create-or-update algorithm, the special task shapes (reverse-ETL, SaaS upsert, fl… |
| [`knowledge/04-mappings/05-mapping-design-consolidation.md`](<../knowledge/04-mappings/05-mapping-design-consolidation.md>) | Which expression idioms, cleanse formulas and transformation shapes work in CDI; how to case names without damaging them; SCD2, reject handling and DQ placement; how to audit task sprawl an… |
| [`knowledge/04-mappings/06-performance-concurrency-job-caps.md`](<../knowledge/04-mappings/06-performance-concurrency-job-caps.md>) | Why small CDI tasks are latency-bound; how linear, staged and consolidated lanes compare; how to stage a lane on its dependency DAG; which locks let event lanes run beside a full refresh; h… |
| [`knowledge/04-mappings/07-changing-pipelines-safely.md`](<../knowledge/04-mappings/07-changing-pipelines-safely.md>) | How to change one task safely (back up, anchored edit, read back, diff, run once, patch the generator); how to prove a big change side by side with parity SQL; the swap gate for replacing t… |
| [`knowledge/04-mappings/08-source-target-gotchas.md`](<../knowledge/04-mappings/08-source-target-gotchas.md>) | How the BigQuery, PostgreSQL, Salesforce, flat-file, JDBC V2 and Snowflake connectors really behave as CDI sources and targets: long text, write dispositions, empty loads, types, temp views… |
| [`knowledge/04-mappings/09-serving-outputs-to-bi-and-apps-freshness-latency-reverse-etl.md`](<../knowledge/04-mappings/09-serving-outputs-to-bi-and-apps-freshness-latency-reverse-etl.md>) | How to serve IDMC-built warehouse tables to BI tools, CRM analytics and applications; views vs tables; how to keep BI extracts fresh without a personal warehouse OAuth login; how to detect… |
| [`knowledge/04-mappings/README.md`](<../knowledge/04-mappings/README.md>) | Build, deploy, run and prove an IDMC Data Integration mapping and its mapping task without the designer, on the source and target the user named; for any new mapping, a rebuild, or a change… |
| [`knowledge/04-mappings/lessons.md`](<../knowledge/04-mappings/lessons.md>) | Lessons: Mappings & Mapping Tasks (CDI) |

### `05-taskflows-schedules`

| File | What it is |
|---|---|
| [`knowledge/05-taskflows-schedules/01-taskflows-schedules.md`](<../knowledge/05-taskflows-schedules/01-taskflows-schedules.md>) | How to create, update, run and monitor linear taskflows over v2; why API-made advanced taskflows cannot be published and what to do instead; how to create, bind, unbind, end and delete sche… |
| [`knowledge/05-taskflows-schedules/README.md`](<../knowledge/05-taskflows-schedules/README.md>) | Chain mapping tasks into linear taskflows, run and monitor them, and put tasks or taskflows on a schedule (create, bind, unbind, end, delete, cut over between orgs) without the UI. |
| [`knowledge/05-taskflows-schedules/lessons.md`](<../knowledge/05-taskflows-schedules/lessons.md>) | But a taskflow created by the API, or copied with FRS CopyEntities, could not be published through active-bpel/asset/v1/publish with its .TASKFLOW.xml path. Its REST/SOAP run URL is minted… |

### `06-cdc-ingestion`

| File | What it is |
|---|---|
| [`knowledge/06-cdc-ingestion/01-dbmi-over-rest-create-deploy-run-stop.md`](<../knowledge/06-cdc-ingestion/01-dbmi-over-rest-create-deploy-run-stop.md>) | Where Database Ingestion (DBMI) answers; which headers it needs; how to create, deploy, start, stop, resume, undeploy and delete a task over REST; the PostgreSQL → BigQuery CDC task body; j… |
| [`knowledge/06-cdc-ingestion/02-cdc-from-postgresql.md`](<../knowledge/06-cdc-ingestion/02-cdc-from-postgresql.md>) | What PostgreSQL needs for log-based CDC through DBMI; which task settings matter; what latency to expect and how to measure it per table; how slots behave and must be handled; how to hand a… |
| [`knowledge/06-cdc-ingestion/03-dbmi-targets-drivers.md`](<../knowledge/06-cdc-ingestion/03-dbmi-targets-drivers.md>) | Which DBMI targets are proven; how to install the Simba BigQuery JDBC driver set; which private-key form each engine accepts; how GCS staging must be granted; PostgreSQL target edge cases;… |
| [`knowledge/06-cdc-ingestion/README.md`](<../knowledge/06-cdc-ingestion/README.md>) | Land a database in the user's target with an initial load plus continuous change data capture through a Database Ingestion (DBMI) task, and create, deploy, start, stop, change and monitor i… |
| [`knowledge/06-cdc-ingestion/lessons.md`](<../knowledge/06-cdc-ingestion/lessons.md>) | Lessons: Mass Ingestion & CDC |

### `07-app-integration`

| File | What it is |
|---|---|
| [`knowledge/07-app-integration/01-cai-asset-lifecycle-author-publish-unpublish-delete.md`](<../knowledge/07-app-integration/01-cai-asset-lifecycle-author-publish-unpublish-delete.md>) | How to author CAI assets headless (clone, in-place change, from-scratch package), publish and unpublish them over asset/v1 on the <pod>-cai host, poll and read every item, delete them throu… |
| [`knowledge/07-app-integration/02-cai-runtime-invoke-urls-control.md`](<../knowledge/07-app-integration/02-cai-runtime-invoke-urls-control.md>) | Which URL invokes a published process (anonymous or authenticated); the request and response contract; what each status code means; how to control runs over restadmin; the limits; where run… |
| [`knowledge/07-app-integration/03-cai-connections-connectors-salesforce-oauth.md`](<../knowledge/07-app-integration/03-cai-connections-connectors-salesforce-oauth.md>) | How service connectors, app connections and processes fit together; where calls run (Cloud Server or agent); how to build a REST service connector; how to keep connection secrets out of exp… |
| [`knowledge/07-app-integration/04-process-server-on-a-secure-agent.md`](<../knowledge/07-app-integration/04-process-server-on-a-secure-agent.md>) | Whether you need the CAI Process Server on an agent; how to enable it headless and prove it runs; how it fails (port 5432, a deleted Tomcat context, a missing keystore) and how to repair it… |
| [`knowledge/07-app-integration/05-cai-troubleshooting-stuck-assets.md`](<../knowledge/07-app-integration/05-cai-troubleshooting-stuck-assets.md>) | In what order to triage a CAI failure; what each publish, import, invoke, connection and monitoring signature means; how to handle assets stuck with duplicate or missing runtime entries; ho… |
| [`knowledge/07-app-integration/06-cai-event-listeners-kafka-amqp-jms.md`](<../knowledge/07-app-integration/06-cai-event-listeners-kafka-amqp-jms.md>) | How to build event-driven CAI headless: Kafka and AMQP (JMS) listener connections, event-bound processes and the native Kafka producer, authored in an import package and published over REST… |
| [`knowledge/07-app-integration/README.md`](<../knowledge/07-app-integration/README.md>) | Author, publish, invoke, change and remove CAI processes, app connections and service connectors headless, including Salesforce OAuth, the Process Server on a Secure Agent and Kafka / AMQP… |
| [`knowledge/07-app-integration/lessons.md`](<../knowledge/07-app-integration/lessons.md>) | Lessons: Application Integration (CAI) |

### `08-data-quality`

| File | What it is |
|---|---|
| [`knowledge/08-data-quality/01-dq-assets-rule-specs-cleanse-dictionaries-verifiers.md`](<../knowledge/08-data-quality/01-dq-assets-rule-specs-cleanse-dictionaries-verifiers.md>) | Which Cloud Data Quality (CDQ) assets exist and where does each one execute? Which can Claude author headless, and with which calls? How do I read a rule specification's logic out of an exp… |
| [`knowledge/08-data-quality/02-profiling-what-is-headless.md`](<../knowledge/08-data-quality/02-profiling-what-is-headless.md>) | Which profiling path fits (Data Profiling profile, catalog-source profiling, CLAIRE DQ agent)? How do I create, update, run, poll and read the run history of a profile over REST? Which samp… |
| [`knowledge/08-data-quality/03-claire-dq-agent-file-based-profiling-cleansing.md`](<../knowledge/08-data-quality/03-claire-dq-agent-file-based-profiling-cleansing.md>) | What can the hosted CLAIRE Data Quality agent (dataqualityagent MCP server) do headless? How do I upload a file, get a profile and a generated cleansing transform back, and apply it? Which… |
| [`knowledge/08-data-quality/04-dq-scorecards-warehouse-pattern-and-data-profiling-scorecards.md`](<../knowledge/08-data-quality/04-dq-scorecards-warehouse-pattern-and-data-profiling-scorecards.md>) | Where can a DQ score live (warehouse tables, Data Profiling scorecard, catalog DQ score), and which one should I build on? How do I bind, run and read each one headless? How do I keep the n… |
| [`knowledge/08-data-quality/05-cleaning-a-large-dataset-with-mappings.md`](<../knowledge/08-data-quality/05-cleaning-a-large-dataset-with-mappings.md>) | How do I use IDMC mappings (Cleanse, rule specifications, match, survivorship) to clean a large table that lives in a fast warehouse, without making every rebuild 10-100 times slower? What… |
| [`knowledge/08-data-quality/README.md`](<../knowledge/08-data-quality/README.md>) | Profile a table, author DQ rule specifications, run and score them, and clean or deduplicate data with IDMC Cloud Data Quality (CDQ): use this whenever a user asks for profiling, DQ rules,… |
| [`knowledge/08-data-quality/lessons.md`](<../knowledge/08-data-quality/lessons.md>) | Topic docs: DQ Assets · Profiling - What Is Headless · CLAIRE DQ Agent · DQ Scorecards · Overturned Beliefs |

### `09-catalog-lineage`

| File | What it is |
|---|---|
| [`knowledge/09-catalog-lineage/01-cdgc-apis-auth.md`](<../knowledge/09-catalog-lineage/01-cdgc-apis-auth.md>) | Which host serves which CDGC route? How do I get the three identity headers (JWT, session, org id)? Which route does which catalog job? What does a CDGC status code mean? How do I prove the… |
| [`knowledge/09-catalog-lineage/02-catalog-sources-create-scan-update-purge.md`](<../knowledge/09-catalog-lineage/02-catalog-sources-create-scan-update-purge.md>) | How do I create, clone, update, scan, poll, rename and purge a catalog source headless? Which option keys does a type accept? Why did a scan end PARTIAL_COMPLETED, 406 or FAILED? How do I t… |
| [`knowledge/09-catalog-lineage/03-glossary-links-classification.md`](<../knowledge/09-catalog-lineage/03-glossary-links-classification.md>) | How do I create, rename and delete glossary domains and terms headless? How do I link terms to assets, curate descriptions and apply classifications? What is still UI-only (bulk accept, ste… |
| [`knowledge/09-catalog-lineage/04-search-lineage-marketplace.md`](<../knowledge/09-catalog-lineage/04-search-lineage-marketplace.md>) | How do I search the catalog with Elasticsearch DSL and page it reliably? How do I walk and count assets? How does CDGC produce CDI lineage, why is it missing, and how do I resolve pending c… |
| [`knowledge/09-catalog-lineage/05-cdgc-gaps-gotchas.md`](<../knowledge/09-catalog-lineage/05-cdgc-gaps-gotchas.md>) | What in CDGC is still not headless, and what is the workaround? Which "UI-only" or "not entitled" verdicts were wrong, and why? Which gotchas make a scan, a search or a lineage answer look… |
| [`knowledge/09-catalog-lineage/README.md`](<../knowledge/09-catalog-lineage/README.md>) | Register and scan sources into Cloud Data Governance and Catalog, load a glossary, link terms and classifications to assets, and produce or read lineage: use this whenever a user asks to ca… |
| [`knowledge/09-catalog-lineage/lessons.md`](<../knowledge/09-catalog-lineage/lessons.md>) | 269 lessons: 241 current, 2 disputed, 26 superseded; evidence dated 2026-06-27 to 2026-12-16. Domain docs: knowledge/09-catalog-lineage. Where each lesson came from (raw sources, org and ap… |

### `10-mdm`

| File | What it is |
|---|---|
| [`knowledge/10-mdm/01-mdm-saas-runtime-vs-design.md`](<../knowledge/10-mdm/01-mdm-saas-runtime-vs-design.md>) | Which MDM SaaS operations are headless and which stay in the Business 360 UI? Which host and headers do MDM calls need? How do I prove a business entity is live without trusting a misleadin… |
| [`knowledge/10-mdm/02-mdm-records-ingest-search-export-cleanup.md`](<../knowledge/10-mdm/02-mdm-records-ingest-search-export-cleanup.md>) | How do I ingest a source record into MDM SaaS, search and export master records past the 10,000 cap, and delete records (one or in bulk)? What do deletes really do, and what must be exporte… |
| [`knowledge/10-mdm/03-business-360-modeling-match-merge.md`](<../knowledge/10-mdm/03-business-360-modeling-match-merge.md>) | Which design clicks does a Business 360 model need, and in which order? How do I create and run a Match and Merge job, and where do its runs show? Why do match-merge results go wrong? What… |
| [`knowledge/10-mdm/04-p360-vs-mdm-saas-licensing-notes.md`](<../knowledge/10-mdm/04-p360-vs-mdm-saas-licensing-notes.md>) | Is "Product 360" the AWS-hosted PIM (P360 Cloud Edition) or the Product 360 app inside MDM SaaS, and how do I tell which one an org holds? How is MDM SaaS licensed and metered, and which in… |
| [`knowledge/10-mdm/05-mastering-a-table-repeatable-playbook.md`](<../knowledge/10-mdm/05-mastering-a-table-repeatable-playbook.md>) | How do I turn one warehouse table into mastered records (one trusted record per real-world thing), step by step, the same way every time? Which match, survivorship and acceptance rules fit… |
| [`knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md`](<../knowledge/10-mdm/06-set-up-mdm-headless-end-to-end.md>) | How do I stand up Multidomain MDM for my own kind of record (a property, a machine, a part), from an empty org to millions of mastered records, without clicking through the Modeler? Which s… |
| [`knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md`](<../knowledge/10-mdm/07-from-sql-and-python-to-cdi-and-mdm.md>) | I have SQL, a stored procedure, Python, pandas or PySpark that cleans, matches and merges records. Which CDI, Data Quality or MDM feature replaces each line? What does each CDI transformati… |
| [`knowledge/10-mdm/README.md`](<../knowledge/10-mdm/README.md>) | Turn duplicate or conflicting records into one trusted master record per real-world thing, natively in MDM SaaS (Business 360, Customer 360) or as IDMC mappings over a warehouse table: use… |
| [`knowledge/10-mdm/lessons.md`](<../knowledge/10-mdm/lessons.md>) | Lessons: MDM |

### `11-mcp-claire`

| File | What it is |
|---|---|
| [`knowledge/11-mcp-claire/01-managed-mcp-servers-catalog-access.md`](<../knowledge/11-mcp-claire/01-managed-mcp-servers-catalog-access.md>) | Which Informatica-managed MCP servers does an org have, and what can each one do? What can no MCP verb do? How do I reach a server and which privileges does it need? What are composite serv… |
| [`knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md`](<../knowledge/11-mcp-claire/02-mcp-auth-oauth-clients.md>) | Which credential should an MCP caller use: session, JWT, OAuth client credentials or an OAuth 2.1 public client? How do I create, scope, rotate and delete OAuth clients headless? How do I g… |
| [`knowledge/11-mcp-claire/03-claire-gpt-prompting-rules-patterns.md`](<../knowledge/11-mcp-claire/03-claire-gpt-prompting-rules-patterns.md>) | How do I word a CLAIRE GPT prompt so it finds the right asset and returns warehouse-exact numbers? Which question shapes pass and which fail? What can CLAIRE GPT change or persist? Why does… |
| [`knowledge/11-mcp-claire/04-agent-style-mcp-async-orchestration-custom-shims.md`](<../knowledge/11-mcp-claire/04-agent-style-mcp-async-orchestration-custom-shims.md>) | How do I drive Informatica's asynchronous agent tools (submit, poll, answer probes)? Why does a CLAIRE MCP server list 0 tools? How do I build a safe stdio shim, a gateway over the managed… |
| [`knowledge/11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md`](<../knowledge/11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md>) | For a given IDMC capability, should I call REST or an MCP server? What is only on one side? What does the same task look like both ways? What do they cost and how fast are they? |
| [`knowledge/11-mcp-claire/06-claire-gpt-use-cases-ranked-for-retail.md`](<../knowledge/11-mcp-claire/06-claire-gpt-use-cases-ranked-for-retail.md>) | Which CLAIRE GPT and CLAIRE agent use cases matter most for a retailer, and how reliably did each work live? Which prompt shape runs each one? What should never be demoed? What is the 15-mi… |
| [`knowledge/11-mcp-claire/07-ecosystem-plugins-registries-community-tools.md`](<../knowledge/11-mcp-claire/07-ecosystem-plugins-registries-community-tools.md>) | Besides the vendor's managed servers, what else exists for driving IDMC from an AI agent or a script? What is in the vendor's own Claude plugin, and how does it relate to this plugin? Where… |
| [`knowledge/11-mcp-claire/README.md`](<../knowledge/11-mcp-claire/README.md>) | Driving IDMC through Informatica's managed MCP servers, your own MCP shims or gateways, and CLAIRE GPT; applies whenever a user wants an agent, Claude or a chat to read, run or change IDMC… |
| [`knowledge/11-mcp-claire/lessons.md`](<../knowledge/11-mcp-claire/lessons.md>) | Topic docs: Managed MCP Servers · MCP Auth & OAuth Clients · CLAIRE GPT - Prompting Rules & Patterns · Agent-Style MCP & Custom Shims · MCP vs REST · Ecosystem: plugins, registries, communi… |

### `12-deploy-migrate`

| File | What it is |
|---|---|
| [`knowledge/12-deploy-migrate/01-export-import-v3-migration-api.md`](<../knowledge/12-deploy-migrate/01-export-import-v3-migration-api.md>) | How do I export, upload and start an import headless? What do REUSE and OVERWRITE do? What does a package not carry, and what must follow an import? What does each MigrationSvc_ error mean?… |
| [`knowledge/12-deploy-migrate/02-editing-packages-safely.md`](<../knowledge/12-deploy-migrate/02-editing-packages-safely.md>) | How do I change a file inside an export package so it still imports? Which checksum lines change? How do I drop failing objects, remap objects off the reserved hosted runtime, swap a mappin… |
| [`knowledge/12-deploy-migrate/03-migration-clone-authoring.md`](<../knowledge/12-deploy-migrate/03-migration-clone-authoring.md>) | How do I author a design object that has no REST create verb? Which object types clone, what do I edit in each, and what follow-up step makes the clone runnable? What does a clone inherit?… |
| [`knowledge/12-deploy-migrate/04-org-to-org-migration-runbook.md`](<../knowledge/12-deploy-migrate/04-org-to-org-migration-runbook.md>) | How do I move a working IDMC estate from one org to another without the UI? Who may write to which org? What are the phases, their evidence and their undo? How do I validate before the cuto… |
| [`knowledge/12-deploy-migrate/05-cutover-rollback.md`](<../knowledge/12-deploy-migrate/05-cutover-rollback.md>) | What are the cutover steps between two IDMC orgs, in order, and the rollback for each? How long is the gap? What can still be rolled back, and when does that end? What happens after the cut… |
| [`knowledge/12-deploy-migrate/06-headless-deletes-org-cleanup.md`](<../knowledge/12-deploy-migrate/06-headless-deletes-org-cleanup.md>) | What can be deleted headless in an IDMC org, with which call, and how do I read the delete back? How do I build a keep list that does not lie, back everything up, and delete in the right or… |
| [`knowledge/12-deploy-migrate/README.md`](<../knowledge/12-deploy-migrate/README.md>) | Moving IDMC design objects between projects, environments or orgs (export, edit, import, clone), cutting over and rolling back, and deleting headless; applies to any promotion, org-to-org m… |
| [`knowledge/12-deploy-migrate/lessons.md`](<../knowledge/12-deploy-migrate/lessons.md>) | Lessons: Migration & Org Management |

### `13-ipu-cost`

| File | What it is |
|---|---|
| [`knowledge/13-ipu-cost/01-ipu-model-mechanics.md`](<../knowledge/13-ipu-cost/01-ipu-model-mechanics.md>) | What is an IPU and how does each service meter against it? How is a compute hour computed? What is free and what is metered? What sits outside the IPU pool? How do I size a workload in IPUs? |
| [`knowledge/13-ipu-cost/02-metering-consumption-exports.md`](<../knowledge/13-ipu-cost/02-metering-consumption-exports.md>) | How do I read IPU consumption headless? Which export job types and windows work, and what do the errors mean? What do the CSV columns hold? What does the Administrator Metering page read, a… |
| [`knowledge/13-ipu-cost/03-entitlement-licenses-job-caps.md`](<../knowledge/13-ipu-cost/03-entitlement-licenses-job-caps.md>) | Is capability X licensed, entitled, selected and running, and where do I read each? What does the monthly job limit look like, and how do I see it coming? What burns jobs and what saves the… |
| [`knowledge/13-ipu-cost/README.md`](<../knowledge/13-ipu-cost/README.md>) | Reading, estimating and lowering IPU consumption, answering "is X licensed?", and staying under the monthly job cap; applies to any cost report, sizing, licence question, cadence plan or "e… |
| [`knowledge/13-ipu-cost/lessons.md`](<../knowledge/13-ipu-cost/lessons.md>) | Every lesson is generic (placeholders <pod>, <domain>, <serverUrl>, <agent_home>, <reId>, <agentId>, <connId>, <orgIdV3>). Where a lesson came from a proof in one org or pod, re-test it in… |

### `14-working-with-claude`

| File | What it is |
|---|---|
| [`knowledge/14-working-with-claude/01-how-claude-reaches-and-drives-idmc.md`](<../knowledge/14-working-with-claude/01-how-claude-reaches-and-drives-idmc.md>) | How does a Claude session log in to IDMC, pick the right host and header, change a task safely, and get a shell on the host that runs the Secure Agent? Which layer (REST, MCP, UI) should a… |
| [`knowledge/14-working-with-claude/02-evidence-discipline.md`](<../knowledge/14-working-with-claude/02-evidence-discipline.md>) | How sure is a finding? How do I tell a real 200, 404 or 405 from an artifact, prove that a write landed, prove that a process is or is not in a data path, read vendor documentation reliably… |
| [`knowledge/14-working-with-claude/03-multi-agent-coordination.md`](<../knowledge/14-working-with-claude/03-multi-agent-coordination.md>) | How do several Claude sessions and subagents share one IDMC program without lockouts, double imports, clobbered files or fake progress? What waits for a human, and how is it asked? How are… |
| [`knowledge/14-working-with-claude/04-ui-automation-with-playwright.md`](<../knowledge/14-working-with-claude/04-ui-automation-with-playwright.md>) | When is an IDMC step truly UI-only, and how is it automated safely when it is? How do I log in, keep the session, capture the UI's own API call, settle a chat harness, and keep evidence fro… |
| [`knowledge/14-working-with-claude/05-environment-traps-windows-git-bash-az-gcloud-docker.md`](<../knowledge/14-working-with-claude/05-environment-traps-windows-git-bash-az-gcloud-docker.md>) | Why does a working IDMC call or a healthy host look broken from this workstation or VM? Which shell, cloud-CLI, Docker, network, disk and BI-tool traps cause it, and what is the exact fix? |
| [`knowledge/14-working-with-claude/06-secrets-hygiene.md`](<../knowledge/14-working-with-claude/06-secrets-hygiene.md>) | Where do secrets leak in IDMC work with Claude? How are they read, passed, rotated, scrubbed from git and sequestered, and how is a KB or package checked before it is shared? |
| [`knowledge/14-working-with-claude/07-control-tower.md`](<../knowledge/14-working-with-claude/07-control-tower.md>) | Where is the Control Tower and how do I open it on Windows? What does each page show, where does the data come from, and what do I do when a page is empty? |
| [`knowledge/14-working-with-claude/README.md`](<../knowledge/14-working-with-claude/README.md>) | The rules that keep a Claude session safe and fast with IDMC: logins, hosts, evidence, gated actions, parallel sessions, UI automation, workstation traps and secrets; applies to every sessi… |
| [`knowledge/14-working-with-claude/lessons-environment-ops.md`](<../knowledge/14-working-with-claude/lessons-environment-ops.md>) | Related: Environment traps · How Claude reaches and drives IDMC · Secrets hygiene · Claude Working Methods lessons · UI Automation lessons |
| [`knowledge/14-working-with-claude/lessons-ui-automation.md`](<../knowledge/14-working-with-claude/lessons-ui-automation.md>) | Related: UI automation with Playwright · Evidence discipline · Claude Working Methods lessons · Environment & Ops lessons |
| [`knowledge/14-working-with-claude/lessons.md`](<../knowledge/14-working-with-claude/lessons.md>) | Related: How Claude reaches and drives IDMC · Evidence discipline · Multi-agent coordination · Secrets hygiene · Environment & Ops lessons · UI Automation lessons |

### `lessons`

| File | What it is |
|---|---|
| [`knowledge/lessons/README.md`](<../knowledge/lessons/README.md>) | Last verified: 2026-11-19, against lessons.jsonl (evidence dates 2026-06-27 to 2026-12-26 across all files). |
| [`knowledge/lessons/error-index.md`](<../knowledge/lessons/error-index.md>) | <!-- GENERATED by toolkit/tools/build_skill_field_lessons.py from knowledge/lessons/lessons.jsonl - do not hand-edit --> |
| [`knowledge/lessons/lessons.jsonl`](<../knowledge/lessons/lessons.jsonl>) | One JSON record per line |
| [`knowledge/lessons/overturned-beliefs.md`](<../knowledge/lessons/overturned-beliefs.md>) | Last verified: 2026-11-20, against lessons.jsonl (overturn dates 2026-06-27 to 2026-11-02). |

### `reference` (generated endpoint and vendor reference)

| Path | Files | Entry file / what it is |
|---|---|---|
| `README.md` | 1 | Where is the endpoint-level row for an IDMC REST route or MCP action, the vendor's own wording on a product, rate or meter, or the IICS-to-IPU licensing background, and how far can each be… |
| `community-code-index.md` | 1 | For a lesson that came from public code, where is the original implementation? Which public repository already does the thing I am about to build? |
| `kb-changelog.md` | 1 | What changed in this KB and when, which beliefs were overturned along the way, and what is still open? |
| `idmc-api-mcp-reference/` | 49 | `README.md`: Everything this corpus knows about what Informatica IDMC can do over its APIs and over MCP, organised by product. Each IDMC service has one section with one table of every endpoint in that… |
| `iics-to-ipus-kb/` | 20 | `README.md`: Maintenance, sourcing and governance notes for this knowledge base. If you are an AI agent asked to improve the KB, read AGENTS.md; it is the contract. To use the KB, open start-here.md. |

## 6. Toolkit

### `toolkit` (root)

| File | What it is |
|---|---|
| [`toolkit/README.md`](<../toolkit/README.md>) | The Python side of the plugin. Standard library only, Python 3.10+. Every script answers --help without logging in, and every write is a dry run until you pass --execute --expect-org <orgId… |
| [`toolkit/check_login.py`](<../toolkit/check_login.py>) | connect to your IDMC org once and print which org it is. |

### `toolkit/lib` (the Python library)

| File | What it is |
|---|---|
| [`toolkit/lib/README.md`](<../toolkit/lib/README.md>) | Which generic scripts drive IDMC headless, how are they configured for your org, and which guards do they apply before a write? |
| [`toolkit/lib/idmc_cai_publish.py`](<../toolkit/lib/idmc_cai_publish.py>) | publish / unpublish CAI assets (service connectors, app connections, processes, taskflows, guides) in dependency waves, poll each job and check EVERY item, then read the state back. |
| [`toolkit/lib/idmc_cdgc.py`](<../toolkit/lib/idmc_cdgc.py>) | CDGC headless: JWT check, catalog sources (list/get/create/update, multipart), scans and job polling, Elasticsearch search, glossary domain/term create with an idempotent registry and undo,… |
| [`toolkit/lib/idmc_dbmi.py`](<../toolkit/lib/idmc_dbmi.py>) | Database Ingestion (DBMI / CDC) tasks headless on the <pod>-ing plane: list, details, status, create, deploy, start / stop / resume / undeploy, and delete (FRS) once undeployed. |
| [`toolkit/lib/idmc_export_import.py`](<../toolkit/lib/idmc_export_import.py>) | v3 migration lifecycle: export -> poll -> download, and upload -> start -> poll -> per-object result -> log, with a REUSE / OVERWRITE choice and a read-back of what landed. |
| [`toolkit/lib/idmc_frs_delete.py`](<../toolkit/lib/idmc_frs_delete.py>) | headless deletes with a dependency check, KEEP guards, leaf-first rounds, per-item result codes and a read-back. Dry-run by default; --execute needs --expect-org <orgIdV3> (the live org is… |
| [`toolkit/lib/idmc_http.py`](<../toolkit/lib/idmc_http.py>) | shared plumbing for the IDMC script library, toolkit/lib (stdlib only). |
| [`toolkit/lib/idmc_login.py`](<../toolkit/lib/idmc_login.py>) | finds and reads IDMC_LOGIN.txt, the one file a user fills in to connect. stdlib only. |
| [`toolkit/lib/idmc_mcp.py`](<../toolkit/lib/idmc_mcp.py>) | Informatica managed MCP servers headless: list the org's registry, list / create / delete an OAuth client (secret written straight to a 0600 file, never printed), and call MCP tools over st… |
| [`toolkit/lib/idmc_mcp_bridge.py`](<../toolkit/lib/idmc_mcp_bridge.py>) | Informatica's managed MCP servers as Claude Code tools, through one local stdio MCP server. |
| [`toolkit/lib/idmc_mdm.py`](<../toolkit/lib/idmc_mdm.py>) | MDM SaaS (Business 360) headless: read and save model objects, see which entities a taskflow loads, start an MDM job and follow it step by step. |
| [`toolkit/lib/idmc_metering.py`](<../toolkit/lib/idmc_metering.py>) | read billed IPU consumption with the asynchronous metering export (read-only, 0 IPU). |
| [`toolkit/lib/idmc_mttask.py`](<../toolkit/lib/idmc_mttask.py>) | mapping tasks (MTT) headless: show, clone a template task (upsert by name), change the custom query safely, run via /api/v2/job and poll the activity log, read the logs. |
| [`toolkit/lib/idmc_oauth21_e2e.py`](<../toolkit/lib/idmc_oauth21_e2e.py>) | end-to-end OAuth 2.1 test (authorization code + PKCE S256, public client) of one IDMC org's managed MCP server. |
| [`toolkit/lib/idmc_objects.py`](<../toolkit/lib/idmc_objects.py>) | READ-ONLY inventory: v3 object search/list, type census, references, path lookup, v2 detail GETs and v2 <-> v3 (frsGuid) id resolution. Importable helpers for the other scripts. |
| [`toolkit/lib/idmc_package_edit.py`](<../toolkit/lib/idmc_package_edit.py>) | edit a v3 export package OFFLINE and keep it importable: change a file, fix exportMetadata.v2.json objectRefs, and rewrite ONLY the changed files' SHA-256 lines in exportPackage.chksum. Nev… |
| [`toolkit/lib/idmc_probe.py`](<../toolkit/lib/idmc_probe.py>) | route discovery that does not fool itself: bogus-twin comparison (filters fake 200s and router artifacts), the empty-POST verb probe, Content-Type variation, a DNS sweep of per-service host… |
| [`toolkit/lib/idmc_runtime_selections.py`](<../toolkit/lib/idmc_runtime_selections.py>) | which services and connectors a runtime environment's Secure Agent runs: show, change a few flags with a diff preview and a "never select all" guard, restore from a backup. |
| [`toolkit/lib/idmc_session.py`](<../toolkit/lib/idmc_session.py>) | org-aware IDMC session: guarded v2 + v3 login, pod hosts, plane headers, JWT, live org proof (whoami) and the --expect-org guard. stdlib only. |
| [`toolkit/lib/idmc_taskflow_schedule.py`](<../toolkit/lib/idmc_taskflow_schedule.py>) | linear taskflows (v2 workflows) and schedules: create/update, bind/unbind with read-back, a binding audit that includes TASK-LEVEL schedules, snapshot/restore for cutovers, and run. |

### `toolkit/tools`

| File | What it is |
|---|---|
| [`toolkit/tools/build_index.py`](<../toolkit/tools/build_index.py>) | rebuild knowledge/INDEX.md, the index of every file in this repository. |
| [`toolkit/tools/build_skill_field_lessons.py`](<../toolkit/tools/build_skill_field_lessons.py>) | regenerate the skill's error-signature index from the KB's own lessons. |
| [`toolkit/tools/build_toolkit_index.py`](<../toolkit/tools/build_toolkit_index.py>) | generate knowledge/index/toolkit.json (Python symbol and CLI map) and knowledge/index/manifest.json. |
| [`toolkit/tools/lookup_capability.py`](<../toolkit/tools/lookup_capability.py>) | map a user's intent to the curated operation record (skill, command, route, tools, risk). |
| [`toolkit/tools/search_lessons.py`](<../toolkit/tools/search_lessons.py>) | ranked, bounded search of the field lessons (knowledge/lessons/lessons.jsonl) and your local lessons. |
| [`toolkit/tools/secret_scan.py`](<../toolkit/tools/secret_scan.py>) | run before you share or commit the informatica-idmc-headless plugin: fails on anything that looks like a credential, an org-specific id you added, or a local path. |
| [`toolkit/tools/sync_lesson_counts.py`](<../toolkit/tools/sync_lesson_counts.py>) | rebuild every lesson count from knowledge/lessons/lessons.jsonl, so the numbers never drift. |
| [`toolkit/tools/validate_index.py`](<../toolkit/tools/validate_index.py>) | validate the plugin's metadata, capability registry, generated indexes and routing scenarios. |

### `toolkit/setup`

| File | What it is |
|---|---|
| [`toolkit/setup/.env.example`](<../toolkit/setup/.env.example>) | IDMC Toolkit credentials template: the keys the BLUEPRINTS need (Salesforce, Snowflake, Postgres, ...). |
| [`toolkit/setup/IDMC_LOGIN.template.txt`](<../toolkit/setup/IDMC_LOGIN.template.txt>) | YOUR IDMC LOGIN |
| [`toolkit/setup/SETUP.md`](<../toolkit/setup/SETUP.md>) | Most people only need the 3 steps in the README: install the plugin, run /informatica-idmc-headless:connect, done. This page is for when you work from a git clone, build a demo blueprint, o… |
| [`toolkit/setup/check_setup.py`](<../toolkit/setup/check_setup.py>) | offline readiness check for the informatica-idmc-headless plugin on a new PC (makes no network call). |

### `toolkit/tests`

| File | What it is |
|---|---|
| [`toolkit/tests/USER_STORIES.md`](<../toolkit/tests/USER_STORIES.md>) | What the plugin promises, one story per row, each with how it is tested. Each story has two halves: |
| [`toolkit/tests/mock_idmc_mcp.py`](<../toolkit/tests/mock_idmc_mcp.py>) | a local stand-in for Informatica's OAuth token endpoint and three managed MCP servers, so the MCP bridge can be tested with no IDMC org and no network. |
| [`toolkit/tests/run_tests.py`](<../toolkit/tests/run_tests.py>) | offline tests for the informatica-idmc-headless plugin: structure, links, lessons, code, and every user story. |

### `toolkit/mapgen` (mapping generator)

| Path | Files | Entry file / what it is |
|---|---|---|
| `README.md` | 1 | Turns a mapping spec (JSON or a Python dict: sources, transformations, expressions, lookups, rule specs, targets, field links) into a real IDMC Data Integration mapping and an importable v3… |
| `exemplar.py` | 1 | read an EXPORTED mapping and print how its sources, targets and lookups are built, so a connector the generator has no template for can be generated from that shape. Offline, standard libra… |
| `mapgen.py` | 1 | mapgen: JSON mapping spec -> real IDMC CDI mapping (+ mapping task, + run). Python 3.10+, standard library only. |
| `profile.example.json` | 1 | Configuration |
| `docs/` | 4 | `HOW_IT_WORKS.md`: In one sentence: you describe a pipeline to Claude in plain English; Claude writes a small JSON spec; mapgen turns the spec into a real Informatica CDI mapping (the same format an IDMC expo… |
| `examples/` | 31 | sub-folders: `combos`, `connectors`, `fixes`, `probes`, `retail` |
| `idmc_mapgen/` | 42 | `__init__.py`: Headless IDMC CDI mapping generator: JSON spec -> IMF -> DTEMPLATE package -> import -> task -> run. |

### `toolkit/demos` (rebuildable blueprints)

| Path | Files | Entry file / what it is |
|---|---|---|
| `BLUEPRINT_CONVENTIONS.md` | 1 | Every folder under demos/ is a blueprint: everything a person (or a Claude session) with no prior context needs to rebuild one demo in their own IDMC org, headless, from an empty org to a v… |
| `README.md` | 1 | Optional, rebuildable examples of whole IDMC builds. Each has a README.md (what and why) and a numbered BUILD.md; every write is a dry run until --execute --expect-org <orgIdV3>. Convention… |
| `bid_desk_document_parsing/` | 43 | `README.md`: A public-sector sales team attaches solicitation PDFs (a bid packet and a signature page) to the agencies in the CRM. One nightly IDMC pipeline reads every new file version, copies it to Sh… |
| `customer_master_csv/` | 6 | `README.md`: The user story: "I have a messy customer CSV. Clean it, find the duplicates, give every real customer one id, and give me a clean CSV back." Built with IDMC on a Secure Agent, from native t… |
| `local_import_clean_crm/` | 15 | `README.md`: What it shows. A person exports contacts from Salesforce to a spreadsheet, edits it the way people do (capitals, stray spaces, five phone formats, state codes, USA, a pasted duplicate, real… |
| `message_bus_kafka_cai/` | 31 | `README.md`: What it shows. A retail integration bus of the Oracle Retail Integration Bus (RIB) pattern (JMS topics, one subscriber adapter per receiving system, a transform / filter / route adapter, ho… |
| `retail_data_foundation/` | 47 | `README.md`: What it shows. A simulated multi-store retail business (customers, memberships, orders, order lines, payments, store visits, products) whose whole data layer runs on Informatica IDMC, built… |
| `salesforce_dirty_to_golden/` | 10 | `README.md`: A customer's messy CRM goes in; one clean customer view comes out, written back into the same Salesforce org. No warehouse, no middle store: the Secure Agent reads Salesforce, IDMC cleans,… |

## 7. Adding a file

Put it where its job lives (a guide in the job folder, a lesson in `knowledge/lessons/lessons.jsonl` and the job's `lessons.md`, code in `toolkit/lib`), give it an `**Answers:**` line, then run `python3 toolkit/tools/build_index.py` and `python3 toolkit/tools/sync_lesson_counts.py`.
