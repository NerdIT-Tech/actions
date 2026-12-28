# Composite action

## Template

`.github/actions/<name>/action.yml`, with longer scripts beside it:

```yaml
name: Build widget
description: >-
  Builds the widget and reports where it went. Requires the calling job to
  have already run actions/checkout.

inputs:
  target:
    description: Build target to compile.
    required: true
  verbose:
    description: Set to 'true' to print each command.
    required: false
    default: "false"

outputs:
  artifact-path:
    description: Path of the built file.
    value: ${{ steps.build.outputs.artifact-path }}

runs:
  using: composite
  steps:
    - name: Check inputs
      shell: bash
      env:
        TARGET: ${{ inputs.target }}
      run: |
        set -euo pipefail
        if [ -z "$TARGET" ]; then
          echo "::error::Set the target input."
          exit 1
        fi

    - name: Build
      id: build
      shell: bash
      env:
        TARGET: ${{ inputs.target }}
        VERBOSE: ${{ inputs.verbose }}
      run: |
        set -euo pipefail
        "$GITHUB_ACTION_PATH/build.sh"
```

## Rules

**Interface**
- Check required and enumerated inputs in the first step and fail with `::error::`. GitHub does not enforce `required: true` on actions.
- Compare flags as strings: `inputs.flag == 'true'`. Every input is a string, and `'false'` is truthy.
- Map inputs through `env:`. Composites get no `INPUT_*` variables.
- Take secrets as inputs and say so in the description. The `secrets` and `vars` contexts are unavailable.
- Give each output a `value:` mapped from a step.

**Steps**
- Set `shell: bash` on every `run`.
- Reach bundled files with `"$GITHUB_ACTION_PATH/..."`.
- Move a script with branches worth testing into a `.sh` file with tests. The `terraform-plan-lock-*` actions are the model.
- Bound slow commands with `timeout`. Composite steps have no `timeout-minutes`; callers can set it on their `uses:` step.

**Cleanup**
- Composites have no `post` step. Undo temporary changes in a last `if: always()` step.
- For state that outlives the action, such as a lock, ship a paired release action for callers to run with `if: always()`.

**README**
- Cover purpose, prerequisites (does it check out code, or expect the caller to?), a working example, inputs, outputs, and the permissions its steps use. A composite runs on the caller's token and cannot declare permissions itself.
