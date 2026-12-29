# Contribute to actions

Changes here reach other repositories' CI without review on their side, because callers follow floating tags. This guide explains how to change a component safely.

## Before you start

- **If you don't have write access, open an issue first** and wait for a maintainer to agree to the change. You can fix a typo or a broken link without an issue.
- **You can use AI tools.** Understand and test the change yourself, say in the pull request that you used them, and answer review comments yourself.
- **Report vulnerabilities privately.** See the [security policy](https://github.com/NerdIT-Tech/.github/blob/main/SECURITY.md).

## Set up

Open the repository in its dev container, which has the test dependencies. To work without it, install Python 3 and run:

```sh
pip install pytest==9.0.2 PyYAML==6.0.3
```

Then run the contract tests:

```sh
python3 -m pytest .github/tests
```

The tests check every component against this repository's rules. They need the release tags, so run `git fetch --tags` if your clone doesn't have them. In a shallow clone, the tag checks are skipped.

CI also runs [actionlint](https://github.com/rhysd/actionlint), [zizmor](https://docs.zizmor.sh/), and yamllint.

## Change a component

1. Read the rules for [actions](.github/actions/README.md) or [reusable workflows](.github/workflows/README.md).
1. Make the change. Update the component's README, if it has one, and its row in the permissions table, if its permissions change.
1. Run the contract tests.
1. Open a pull request. Change one component at a time when you can, because the pull request title sets the version of every component that it touches.

Don't edit `CHANGELOG.md` files or `.release-please-manifest.json`. release-please writes them.

## Add a component

1. Create `.github/actions/<name>/action.yml` or `.github/workflows/reusable-<name>.yml`.
1. Register it in `.release-please-config.json`. Copy a neighboring entry.
1. Add it to the catalog in [README.md](README.md#catalog).
1. For a reusable workflow, add its permissions to the table in the [workflow guide](.github/workflows/README.md#conventions).

The contract tests fail if you miss one of these steps.

## Title the pull request

Pull requests are squash-merged, so the title becomes the commit message and sets the next version:

```text
<type>(<scope>): #<issue> <subject>
```

For example: `fix(terraform-plan): #42 keep the plan comment on failure`.

| Title | Next version from `1.0.0` | Next version before `1.0.0` |
|---|---|---|
| `fix`, `perf` | Patch | Patch |
| `feat` | Minor | Patch |
| Any type with `!`, such as `feat(tflint)!:` | Major | Minor |
| `docs`, `style`, `refactor`, `test`, `chore`, `build`, `ci` | No release | No release |

A pull request without an issue needs the `no-issue-required` label from a maintainer. The label turns off the title check, so take care with the type.

### Breaking changes

Mark a change as breaking if a caller on the floating tag could notice it without changing anything. That includes:

- Removing or renaming an input, output, or secret, or adding a required one
- Changing a default
- Needing a new permission
- Renaming a job, because required status checks match on job names
- Requiring a newer runner, or dropping an operating system

## Release

After a merge to `main`, release-please opens or updates one release PR for each component that has changes to release. When a maintainer merges it, the component gets a new tag, and its floating tag moves. Callers on the floating tag use the new version from their next run.
