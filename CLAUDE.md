# Informatica IDMC Headless Plugin (instructions for Claude)

**Answers:** What is this repository, how is it laid out, and what must I do before answering an Informatica IDMC / IICS question or changing anything here?

This repo is one Claude Code plugin, `informatica-idmc-headless`, for working with Informatica IDMC (IICS) without its UI: REST APIs and Informatica's managed MCP servers (CDI, CAI, CDQ, CDGC, MDM, DBMI/CDC, Secure Agents, connections, IPU cost).

## Start here

- Map of every file, with a find-it-by-question table: `knowledge/INDEX.md` (generated; never edit by hand).
- Router for "I want to do X": `knowledge/00-start-here/README.md`. Rules every session follows: `knowledge/RULES.md`.
- Search the field lessons before anything else, in the OKF bundle: `python3 toolkit/okf_tower/okf.py search "<error or thing>" [--domain cdi]` (trust tier + freshness per hit; `get <id>` for one lesson).
- Errors (401, 403, 404, 405, 500, zero-byte 200): `knowledge/00-start-here/04-error-triage.md`.

## Layout

- `commands/` slash commands (`/informatica-idmc-headless:<name>`); `skills/` one skill per IDMC area, loaded on request match.
- `knowledge/` one folder per job (`01-login-and-orgs` ... `14-working-with-claude`), lessons, reference.
- `toolkit/` standard-library Python: `lib/` library, `mapgen/` generator, `demos/` blueprints, `tools/` repo tools, `tests/`.

## Rules when working on IDMC

- Every write is a dry run until `--execute --expect-org <orgIdV3>`; prove the org first. Never retry a failed login.
- Never print or store secrets in the repo. Keep a login file outside the plugin.
- Keep evidence states honest: proven, documented, reported, rejected, untested.

## Rules when editing this repo

- Keep everything generic: no org ids, hosts, IPs, customer or people names, emails, tokens (use `<pod>`, `<orgIdV3>`...). See `.github/CONTRIBUTING.md`.
- Lessons: one JSON line in `knowledge/lessons/lessons.jsonl` plus the job folder's `lessons*.md`, then `python3 toolkit/tools/sync_lesson_counts.py`, `python3 toolkit/tools/build_skill_field_lessons.py` and rebuild the OKF bundle (`python3 toolkit/okf_tower/build_okf.py knowledge/lessons/lessons.jsonl knowledge/okf`).
- Guides, cheat sheets (`knowledge/<job>/README.md`), `RULES.md`, the IPU and API reference sections and the demo `README.md`/`BUILD.md` files are
  OKF concepts too (`knowledge/okf/guides/`, generated: edit the source file, never the concept). After changing any of them, rebuild the
  OKF bundle with the same command; the tests fail on a stale bundle.
- Before a PR: `python3 toolkit/tests/run_tests.py` (must print `ALL PASSED`) and `python3 toolkit/tools/secret_scan.py` (`CLEAN`). Regenerate the index with `python3 toolkit/tools/build_index.py`.
