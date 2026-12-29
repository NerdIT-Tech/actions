# Open questions about platform behaviour

Checked 2026-12-28 by reading sources. No workflow was run.

## 1. Does step-level `$/` work when the caller is in another repository?

Evidence: the documentation says yes: "`$/` always resolves against the repository of the file it appears in, not the repository that called it." (docs-workflow-syntax) This repository's own incident isn't evidence against it. Callers of `reusable-semantic-pr-title.yml` ended in `startup_failure` from 2026-12-06, and commit 683ca1a replaced the `$/` step as an unconfirmed fix. The run pages show another cause: GitHub blocks `pull_request_target` in public repositories by default. The calls passed after the callers moved to `pull_request`, but by then the `$/` step was gone.
Status: open, but probably yes. No call from another repository has tested it (#8).
Settle it by: calling `reusable-lint-go.yml` from another repository at its current release.
Until then: test each reusable workflow from another repository before relying on it.

## 2. Where does a missing permission grant fail?

Evidence: `.github/workflows/README.md` says it fails inside the called workflow, not at the call site. GitHub's parser source reports the error on the calling job, and this repository's `test_references.py` and `zizmor.yml` describe a startup failure with no jobs. That github.com runs this same parser is an assumption.
Status: open, but the README is probably wrong.
Settle it by: calling a workflow with one scope left out, and reading the run page.
Until then: expect the whole run to fail before any job starts.

## 3. Which runner version makes `$/` safe inside an `action.yml`?

Evidence: the changelog says 2.336.0. Runner 2.338.0 then added `$/` support to a second manifest parser.
Status: open. It matters only for self-hosted runners.
Settle it by: running a nested composite on a 2.336.0 runner.
Until then: ask self-hosted callers for 2.338.0 or newer.

## 4. Do callers that require lockfiles need this repository to have one?

Evidence: "A reusable workflow's dependencies are covered by the lockfile of the repository where it's defined, not by the lockfile of the repository that calls it." (docs-lockfiles) This repository has none. Blocked runs are inferred, not documented.
Status: open. It matters only if a caller turns the policy on.
Settle it by: enabling the policy on a test repository.
Until then: keep hash pins everywhere.

## 5. Do `vars` in a called workflow come from the caller?

Evidence: not stated in the documentation. Inferred.
Status: open.
Settle it by: printing one from a called workflow.
Until then: take configuration as inputs.
