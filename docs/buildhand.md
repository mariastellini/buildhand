# buildhand settings

This file tells buildhand how this repository works. Every buildhand command reads it
first. Edit it by hand, or run `/buildhand:setup` again.

## Tracker

### GitHub Issues

| Setting | Value |
|---|---|
| Tracker | `github` |
| Repository | `mariastellini/buildhand` |
| Task marker | label `buildhand` |

Each stage and each priority is shown by a label of its own, so there is nothing to map.

## Repository

| Setting | Value |
|---|---|
| GitHub repository | `mariastellini/buildhand` |
| Base branch | `main` |
| Merge method | squash |
| Run command | not yet decided - the project is a plugin made of text files, with nothing to start |
| Test command | `for f in .claude-plugin/*.json; do python3 -m json.tool "$f" > /dev/null \|\| exit 1; done` |
| Automated checks | `Tests`, on every pull request |

## Notes for buildhand

- The project has no real tests yet. The test command only confirms that the plugin's two
  manifest files are well-formed. The first task that needs more should extend both the
  test command above and the `Tests` workflow.
- This repository is the buildhand plugin itself. The copy of buildhand that runs in a
  session is the installed one, not the files in this checkout, so a change here takes
  effect only after the plugin is updated.
- In the test command above, the `\|` is a table escape; the real command uses `||`.
