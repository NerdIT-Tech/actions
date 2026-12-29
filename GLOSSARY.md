# NerdIT-Tech actions

The shared building blocks that NerdIT-Tech repositories run in GitHub Actions, and how they're versioned.

## Components

**Component**:
A composite action or reusable workflow that this repository releases on its own version.
_Avoid_: Package, module, shared action (when a workflow could be meant)

**Caller**:
A workflow or action, usually in another repository, that uses a component.
_Avoid_: Consumer, client, user

**Caller grant**:
The permissions that a caller must give the job that calls a reusable workflow.

## Releases

**Floating tag**:
A `<component>/v<major>` tag that moves to each new release of that major version.
_Avoid_: Major tag, latest tag

**Release PR**:
The pull request that publishes one component's next version when it merges.
_Avoid_: Version bump PR

## Terraform locks

**Plan lock**:
One pull request's exclusive claim to plan against a Terraform state. It outlasts any single command.
_Avoid_: Terraform lock, PR lock

**State lock**:
The lock that Terraform or OpenTofu itself holds while a command uses the state.
_Avoid_: Terraform lock
