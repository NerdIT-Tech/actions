# Reusable workflow

## Template

`.github/workflows/reusable-<purpose>.yml`:

```yaml
# Release component: reusable-widget
# Pin from another repo as reusable-widget.yml@reusable-widget/v0.
name: Build widget

on:
  workflow_call:
    inputs:
      target:
        description: Build target to compile.
        type: string
        required: true
      upload:
        description: Upload the result as an artifact.
        type: boolean
        default: false
    secrets:
      REGISTRY_TOKEN:
        description: Token used to fetch private modules.
        required: true
    outputs:
      artifact-path:
        description: Path of the built file.
        value: ${{ jobs.build.outputs.artifact-path }}

permissions: {}

defaults:
  run:
    shell: bash

jobs:
  build:
    name: Build widget
    runs-on: ubuntu-latest
    timeout-minutes: 15
    permissions:
      contents: read  # checkout
    outputs:
      artifact-path: ${{ steps.build.outputs.artifact-path }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false

      - name: Build
        id: build
        env:
          TARGET: ${{ inputs.target }}
          REGISTRY_TOKEN: ${{ secrets.REGISTRY_TOKEN }}
        run: |
          set -euo pipefail
          if [ -z "$REGISTRY_TOKEN" ]; then
            echo "::error::REGISTRY_TOKEN is empty."
            exit 1
          fi
          make "$TARGET"
          echo "artifact-path=dist/$TARGET" >> "$GITHUB_OUTPUT"
```

## Rules

**Interface**
- Type every input, with `boolean` for flags. A caller passing an unknown input gets an error, so removing one breaks callers.
- Declare each secret, and show callers passing it by name instead of `secrets: inherit`.
- Test secrets for an empty value. `required: true` checks only that something was passed.
- For an environment secret, set `environment` on the job here. The calling job cannot set it, and must still pass the secret.
- Take configuration as inputs. The caller's `env` does not arrive.
- Map outputs from step to job to workflow. Under a caller's matrix only one leg's output survives, so upload per-leg artifacts instead.

**Context**
- `github`, the event payload and `actions/checkout` all describe the caller. `job.workflow_*` describes this file.
- State the supported trigger events in the README or the file header.

**Permissions**
- Set `permissions: {}` at the top, then commented grants on each job.
- Add the workflow's row to the "Caller must grant" table in `.github/workflows/README.md`. A called workflow can lower the caller's token but never raise it.
- For OIDC, have the caller grant `id-token: write`, and restrict the cloud trust policy on `job_workflow_ref`. That claim includes the ref the caller used, so allow every supported pin style.

**Bounds**
- Set `timeout-minutes` on every job. The calling job cannot, and the default is six hours.
- Set `defaults.run.shell: bash` to get `pipefail`.
- Leave concurrency to the caller unless the workflow guards a shared resource. If it does, start the group with a literal component name and include every input that makes two calls different; otherwise a caller's second call cancels its first. `github.workflow` is the caller's name.
- For deployments, Terraform applies and similar, use `cancel-in-progress: false` with `queue: max`. Without `queue: max`, a newly queued run replaces the pending one.
- Set `fail-fast: false` on a matrix that changes real infrastructure.
- Limits: ten workflow levels, 50 unique reusable workflows per caller file.
