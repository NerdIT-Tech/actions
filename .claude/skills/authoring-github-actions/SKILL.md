---
name: authoring-github-actions
description: Author GitHub composite actions and reusable workflows. Use when creating, changing or reviewing an action.yml or a workflow_call workflow, choosing between the two, or deciding whether a change to one is breaking.
---

# Authoring GitHub Actions

A shared component is a **public API running in a stranger's job**: callers depend on its interface, and every value, context and trigger inside it belongs to them.

When reviewing, skip to step 3 and report each rule broken, with file and line.

## 1. Choose the type

| It must own | Build |
|---|---|
| only steps, mixed into the caller's job | composite action |
| its runner, permissions, environment, matrix or concurrency | reusable workflow |
| guaranteed end-of-job cleanup, or substantial API logic | JavaScript action |

This repository's tests accept only composites among actions, so raise a JavaScript action with the user first.

Done when the type is chosen and no existing component in `.github/actions/` or `.github/workflows/` already does the job.

## 2. Build it

Read the file for the type, start from its template, and apply its rules:

- composite action: [composite-action.md](composite-action.md)
- reusable workflow: [reusable-workflow.md](reusable-workflow.md)

Done when every rule in that file is met or its exception is explained in a comment.

## 3. Apply the shared rules

**Untrusted values**
- Route every `${{ }}` value through `env:` and read it as `"$NAME"`. `${{ env.NAME }}` is still template expansion. The same goes for `script:` in `actions/github-script`: use `process.env`.
- Build optional arguments as a bash array.
- Pass state with `GITHUB_OUTPUT`. If callers must set `GITHUB_ENV`, accept only lines matching `KEY=VALUE`.
- Use a random delimiter for multiline outputs. For arbitrary data, write a file and output its path.
- Escape `%`, CR and LF before putting data in `::error::` and similar commands.

**Shell**
- Start multi-line scripts with `set -euo pipefail`. Explicit `shell: bash` gives `-e` and `pipefail`; an omitted shell gives only `-e`; neither gives `-u`.
- Install or check for each tool. Runner images drop tools between versions.

**References**
- Third-party: full SHA plus an exact version comment (`# v7.0.1`), looked up from the release and never recalled. Keep these pins in `action.yml` even if the repository adopts a lockfile, which does not cover composites on their own.
- This repository: `$/.github/...` with no `@ref`. Step-level `./` resolves in the caller's checkout. Before adding a `$/` step to a reusable workflow, read [open question 1](references/open-questions.md): no call from another repository has tested it.
- Checkout: `persist-credentials: false` unless a later step needs git access.

**Failure**
- After `continue-on-error`, read `outcome`; `conclusion` reports success.
- An `if:` that must run after a failure needs `failure()` or `!cancelled()`. Keep `always()` for cleanup.
- Write `if:` on one line. A block scalar around `${{ }}` is always true.

**Triggers**
- Design for `pull_request`. Under `pull_request_target` or `workflow_run`, treat pull request code and artifacts as hostile: read them as data, never execute them.

Done when each rule has been checked against every step in the component.

## 4. Classify the change

Mark the commit breaking (`feat!:`) if it does any of these, because callers on the floating major tag receive it without review:

- removes or renames an input, output or secret, or adds a required one
- changes a default in a way callers can notice
- needs a new permission
- raises the minimum runner version or drops a runner OS
- changes a job id or name, which required status checks match on

To rename an input gently, add the new one, set `deprecationMessage` on the old (actions only), and remove it in the next major version.

## 5. Verify

1. Register a new component in `.release-please-config.json`, copying a neighbouring entry.
2. Run `python3 -m pytest .github/tests` (needs `pytest` and `pyyaml`).
3. Run actionlint on workflows and zizmor on both types, if installed. actionlint skips composite steps, so run shellcheck on their scripts.
4. Call the component from a CI workflow and assert on an output. Include one failing case.
5. For a reusable workflow, say whether it has been called from another repository. In-repository calls cannot reveal cross-repository faults.

Done when each check has passed, or is reported to the user as not run.

## Evidence

Platform facts were read on 2026-12-28, and GitHub changed many of them that year. Before relying on a limit, date or version, or when asked why a rule exists, search [references/evidence.md](references/evidence.md) by keyword; it holds quotes and pinned sources. Behaviour the sources leave unsettled is in [references/open-questions.md](references/open-questions.md).
