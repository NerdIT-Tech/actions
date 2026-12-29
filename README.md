# actions

Composite actions and reusable workflows shared across NerdIT-Tech repositories. Each one is a **component** with its own version, changelog, and release tags. See [GLOSSARY.md](GLOSSARY.md) for the terms.

## Use a component

Call a composite action from a step:

```yaml
steps:
  - uses: actions/checkout@v7

  - uses: NerdIT-Tech/actions/.github/actions/terraform-fmt@terraform-fmt/v2
    with:
      tofu-version: "1.13.13"
```

Call a reusable workflow from a job, and grant the permissions that it needs:

```yaml
jobs:
  lint:
    uses: NerdIT-Tech/actions/.github/workflows/reusable-lint-go.yml@reusable-lint-go/v0
    permissions:
      contents: read
```

The [workflow guide](.github/workflows/README.md#conventions) lists the permissions that each reusable workflow needs. A run fails if the caller grants less.

### Choose a version

Tags belong to one component. There is no repository-wide `v1`.

| Pin to | Example | You get |
|---|---|---|
| Floating tag (recommended) | `terraform-plan/v2` | Fixes and features as they're released |
| Exact tag | `terraform-plan/v2.0.0` | One release |
| Full commit SHA | `8980fa0b65ed7905d12e7eb5c99f2143a2a13e62` | Content that can't change. Dependabot can update it. |

**A `v0` floating tag can include breaking changes.** Before `1.0.0`, a breaking change raises only the minor version. To avoid surprises, pin a `0.x` component to an exact tag or a commit SHA.

An action's changes are in the `CHANGELOG.md` file in its directory. A reusable workflow's changes are in the [releases](https://github.com/NerdIT-Tech/actions/releases). Releases from before December 28, 2026 are in [NerdIT-Tech/.github](https://github.com/NerdIT-Tech/.github/releases).

## Catalog

Each entry's `action.yml` or workflow file documents its inputs and outputs.

### Terraform and OpenTofu

From `v2`, the components that run the CLI use OpenTofu. Their `v1` tags use Terraform.

| Component | Purpose |
|---|---|
| [terraform-init](.github/actions/terraform-init/README.md) | Install OpenTofu and run `tofu init` |
| [terraform-init-s3](.github/actions/terraform-init-s3/README.md) | Assume an AWS role and initialize an S3 backend |
| [terraform-fmt](.github/actions/terraform-fmt/README.md) | Fail when a `.tf` file isn't formatted |
| [terraform-validate](.github/actions/terraform-validate/README.md) | Run `tofu validate` and annotate the errors |
| [tflint](.github/actions/tflint/README.md) | Run TFLint recursively |
| [terraform-lint-scan](.github/actions/terraform-lint-scan/README.md) | Run format, validate, TFLint, and Trivy checks together, without a backend |
| [terraform-plan](.github/actions/terraform-plan/README.md) | Run `tofu plan` and post the plan on the pull request |
| [terraform-release-lock](.github/actions/terraform-release-lock/README.md) | Remove a leftover state lock from an S3 backend |
| [terraform-plan-lock-acquire](.github/actions/terraform-plan-lock-acquire/README.md) | Take the plan lock for a pull request |
| [terraform-plan-lock-check](.github/actions/terraform-plan-lock-check/README.md) | Report who holds the plan lock |
| [terraform-plan-lock-release](.github/actions/terraform-plan-lock-release/README.md) | Release the plan lock |

### Go

| Component | Purpose |
|---|---|
| [reusable-build-go](.github/workflows/reusable-build-go.yml) | Build a Go module |
| [reusable-test-go](.github/workflows/reusable-test-go.yml) | Run tests, comment on failures, and upload coverage to Codecov |
| [reusable-e2e-go](.github/workflows/reusable-e2e-go.yml) | Run end-to-end tests against a live ServiceNow instance |
| [reusable-lint-go](.github/workflows/reusable-lint-go.yml) | Run golangci-lint |
| [reusable-check-go-deps](.github/workflows/reusable-check-go-deps.yml) | Check that `go.mod` and `go.sum` agree |
| [reusable-check-license](.github/workflows/reusable-check-license.yml) | Check license headers |
| [reusable-govulncheck](.github/workflows/reusable-govulncheck.yml) | Scan for known vulnerabilities |
| [setup-go-env](.github/actions/setup-go-env/action.yml) | Check out the repository and install Go |
| [go-test](.github/actions/go-test/action.yml) | Run `go test`, with optional coverage and tparse output |
| [install-tparse](.github/actions/install-tparse/action.yml) | Install tparse |
| [check-go-deps](.github/actions/check-go-deps/action.yml) | Check that `go.mod` and `go.sum` agree, as a step |

### Documentation

| Component | Purpose |
|---|---|
| [reusable-docs-gate](.github/workflows/reusable-docs-gate.yml) | Run the Vale and snippet checks together |
| [reusable-docs-build](.github/workflows/reusable-docs-build.yml) | Build a Docusaurus site |
| [reusable-vale-lint](.github/workflows/reusable-vale-lint.yml) | Lint prose with Vale |
| [reusable-check-snippets](.github/workflows/reusable-check-snippets.yml) | Compile Go snippets and check their references |
| [docs-build](.github/actions/docs-build/action.yml) | Build a Docusaurus site, as a step |
| [vet-go-snippets](.github/actions/vet-go-snippets/action.yml) | Compile the Go snippets in the docs |
| [check-snippet-regions](.github/actions/check-snippet-regions/action.yml) | Check that docs pages and snippet regions match |

### Pull requests and issues

| Component | Purpose |
|---|---|
| [reusable-semantic-pr-title](.github/workflows/reusable-semantic-pr-title.yml) | Check that a pull request title follows Conventional Commits |
| [reusable-stale-issues](.github/workflows/reusable-stale-issues.yml) | Mark and close inactive issues |
| [reusable-sync-issue-labels](.github/workflows/reusable-sync-issue-labels.yml) | Add and remove labels on a list of issues |
| [semantic-pull-request](.github/actions/semantic-pull-request/README.md) | Check a pull request title, as a step |
| [create-pr](.github/actions/create-pr/action.yml) | Commit staged changes to a branch and open a pull request |
| [resolve-pr](.github/actions/resolve-pr/README.md) | Find the pull request that produced a merge commit |

### CI and security

| Component | Purpose |
|---|---|
| [reusable-actionlint](.github/workflows/reusable-actionlint.yml) | Lint GitHub Actions workflows |
| [reusable-yaml-lint](.github/workflows/reusable-yaml-lint.yml) | Lint the YAML files that changed |
| [reusable-zizmor](.github/workflows/reusable-zizmor.yml) | Audit workflows for security problems |
| [reusable-codeql](.github/workflows/reusable-codeql.yml) | Run CodeQL analysis |
| [reusable-scorecard](.github/workflows/reusable-scorecard.yml) | Run OpenSSF Scorecard |
| [reusable-workflow-tests](.github/workflows/reusable-workflow-tests.yml) | Run a repository's pytest contract tests |
| [detect-changes](.github/actions/detect-changes/action.yml) | Report whether files that match a pattern changed |
| [check-secret](.github/actions/check-secret/action.yml) | Report whether secrets are set |

## Move from NerdIT-Tech/.github

These components used to live in `NerdIT-Tech/.github`. To update a caller, change `NerdIT-Tech/.github/` to `NerdIT-Tech/actions/` and keep the rest. The old tags still work, but they get no new releases. [ADR 0001](docs/adr/0001-separate-repository-same-layout.md) explains the move.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). To report a vulnerability, follow the [security policy](https://github.com/NerdIT-Tech/.github/blob/main/SECURITY.md).

## License

[MIT](LICENSE)
