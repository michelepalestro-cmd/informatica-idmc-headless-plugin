# Capability registry

**Answers:** Which IDMC operations does this plugin know about, what skill, command, route, tools, prerequisites, risk and
verification belong to each, and how does Claude find one without reading the repository?

**Read when:** you add or change an operation, you are about to choose between REST and MCP for a task, or a lookup returns
the wrong operation.

**Key rules:**
- The registry is a discovery and policy input, never an execution engine and never an authorization: org proof, `--execute
  --expect-org <orgIdV3>`, user approval and read-back still apply (L-METHOD-065).
- `evidence.status` is what the repository's own lessons report (`repo_reported`) or that someone re-ran it (`verified`, with
  `last_verified`). Do not raise it without a dated run; a route marked `documented_not_exercised` stays that way until one.
- A function existing in `knowledge/index/toolkit.json` does not make it safe or supported: curate here, verify in tests.
- Every operation that is not `read` must list `org_verified` in `requires` and have an approval other than `none`.

**Related:** [Index of the repo](../knowledge/INDEX.md) · [Start here](../knowledge/00-start-here/README.md) ·
[MCP vs REST](../knowledge/11-mcp-claire/05-mcp-vs-rest-when-to-use-which.md) · [Lessons](../knowledge/lessons/README.md)

**Last verified:** 2026-12-15 (structure and references by `toolkit/tools/validate_index.py`; no tenant run).

## Use

```
python3 toolkit/tools/lookup_capability.py --query "create mapping" --limit 3
python3 toolkit/tools/lookup_capability.py --show cdi.mapping.create
python3 toolkit/tools/search_lessons.py --query "mapping import failure" --domain cdi --limit 5
python3 toolkit/tools/validate_index.py
```

## Record fields (schema_version 1)

| Field | Meaning |
|---|---|
| `id`, `domain`, `summary`, `intents` | stable id (`domain.object.action`), one line, the phrases users say |
| `skill`, `command` | the skill to read and the slash command (or `null`) |
| `routes[]` | `kind` (`rest`, `mcp`, `python`, ...), `status` (`proven`, `documented`, `documented_not_exercised`, `unverified`), exactly one `preferred`, a `note` |
| `toolkit_refs`, `knowledge_refs`, `lesson_tags` | files that exist (checked) and tags for lesson search |
| `requires` | preconditions such as `org_verified`, `connections`, `runtime`, entitlements |
| `risk`, `approval` | `read` / `write` / `spend` / `destructive`; `none` or what the user must approve |
| `verification` | the read-back that proves the result |
| `evidence` | `status`, `source` (lesson ids, checked to exist), `last_verified` |

Add an operation: append a record, run `python3 toolkit/tools/build_toolkit_index.py`, `python3 toolkit/tools/build_index.py` and
`python3 toolkit/tools/validate_index.py`, and add a routing scenario to `evals/scenarios.json`.
