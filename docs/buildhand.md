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
| Stages and priorities shown with | `board` |

#### Shown on a board

The board is a GitHub Project. Tasks are still issues in the repository; the board only
shows them. Changing a card by hand, its column or its priority, does not change the task.

| Setting | Value |
|---|---|
| Board owner | `mariastellini` |
| Board number | `4` |
| Board link | `https://github.com/users/mariastellini/projects/4/views/2` |
| Stage field | `Status` |
| Priority field | `Priority` |

**Stage map.** Which column of the board shows each stage. Several stages may share a
column; the exact stage is always written on the ticket under `## Stage`.

| Stage | Column |
|---|---|
| Captured | `Captured` |
| Briefing | `Briefing` |
| Ready to build | `Ready to build` |
| Building | `Building` |
| Checking | `Checking` |
| Ready to accept | `Ready to accept` |
| Done | `Done` |
| Dropped | `Dropped` |

**Priority map.** Which option of the priority field shows each priority. The priority
itself is always written on the ticket under `## Priority`.

| buildhand | Board priority |
|---|---|
| Urgent | `Urgent` |
| Next | `Next` |
| Soon | `Soon` |
| Someday | `Someday` |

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
  effect only after a new version is released and the plugin is updated.
- **Releasing a version** is a task of its own and needs the owner's explicit word; accepting
  another task is not enough. Until
  then, leave the version number alone and list a change people would notice in `CHANGELOG.md`,
  under `## Unreleased`. To release, raise the number in `.claude-plugin/plugin.json` and in the
  README's Status, and rename `## Unreleased` to the new number.
- This repository's tasks and pull requests are written to be read by anyone. Keep private
  information out of them.
