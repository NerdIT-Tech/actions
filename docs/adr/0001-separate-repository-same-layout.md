# Keep the components in their own repository, with the old layout

The components lived in `NerdIT-Tech/.github`, where a file such as `CONTRIBUTING.md` becomes the default for every repository in the organization. That left no place to document component development. In December 2026, we moved them to `NerdIT-Tech/actions` with their full history and tags, and kept the `.github/actions/<name>` layout.

## Considered options

- **Stay in `.github`**: no caller has to change, but the organization's defaults and the components' docs keep competing for the same files.
- **Rename `.github`**: GitHub doesn't redirect action references after a rename, so every caller would break at once.
- **Move actions to the repository root**: paths would be shorter, but every existing tag contains the old layout. Callers couldn't use a tag from before the move.

## Consequences

- References repeat themselves: `NerdIT-Tech/actions/.github/actions/<name>`.
- The tags in `NerdIT-Tech/.github` must stay, because they keep callers that haven't moved working.
- Issue and pull request numbers in changelogs and commits from before the move refer to `NerdIT-Tech/.github`.
