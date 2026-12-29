# AGENTS.md

Composite actions and reusable workflows that other NerdIT-Tech repositories call. Each is a **component**, released on its own. Callers follow floating tags, so a merged and released change reaches them without review.

## Layout

- `.github/actions/<name>/` and `.github/workflows/reusable-<name>.yml`: the components. The other workflows are this repository's own CI.
- `.github/tests/`: contract tests that check every component against the rules.
- `GLOSSARY.md`: the terms. Use them in prose, names, and commits.
- `docs/adr/`: decisions. Read the ones that relate to your change.

## Before you edit

- **Creating, changing, or reviewing a component:** run the `authoring-github-actions` skill.
- **Titling a pull request, or judging whether a change is breaking:** read `CONTRIBUTING.md`. The title sets the released version.

## Rules that differ from defaults

- Reference this repository's components as `$/.github/...`, with no `@ref`. `./` resolves in the caller's checkout.
- Pin third-party actions to a full commit SHA with an exact version comment.
- release-please owns `CHANGELOG.md` files and `.release-please-manifest.json`.
- Tags are the public interface. Leave existing tags in place. The release workflow moves the floating ones.
- `README.md` lists every component, and `.github/workflows/README.md` lists every caller grant. The tests parse both.
- An issue number in a changelog entry or commit from before December 28, 2026 refers to `NerdIT-Tech/.github`.

## Verify

```sh
python3 -m pytest .github/tests
```

A call from inside this repository can't show a cross-repository fault. For a reusable workflow, say whether another repository has called it.

## Writing standard

Write all output, including replies, commits, pull requests, comments, and docs, in the [Google developer documentation style](https://developers.google.com/style).
