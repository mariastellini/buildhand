# buildhand settings

This file tells buildhand how this repository works. Every buildhand command reads it
first. To change anything under Tracker, run `/buildhand:setup` again rather than editing it
here: setup also updates the open tasks. The rest can be edited by hand or through setup.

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
| Test command | `python3 tests/run.py` |
| Automated checks | `Tests`, on every pull request |

## Notes for buildhand

- The project is text, so its tests check the text: that the plugin's manifest files are
  well-formed, that the settings starter and the GitHub instructions cover every stage and
  priority, and that links between files work. They cannot show that an instruction works
  when followed. The `Tests` workflow runs the same command; add new checks to
  `tests/run.py`.
- This repository is the buildhand plugin itself. The copy of buildhand that runs in a
  session is the installed one, not the files in this checkout, so a change here takes
  effect only after the plugin is updated.
