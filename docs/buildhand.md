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

## Releasing

How accepted changes reach the people who use the project. `/buildhand:release` follows this.

| Setting | Value |
|---|---|
| Merging puts changes live | `no` |
| How changes reach people | They go out as a new numbered version of the plugin. People who installed it get it when they update, or by themselves if they turned on auto-update. Someone who installs it for the first time also gets changes that are merged but not in a version yet. |
| Who gets them | Everyone who has installed buildhand. |
| Version number | `version` in `.claude-plugin/plugin.json`. Raise the middle number if something is new or works differently, and the last one if the version only repairs things. |
| Steps to release | 1. On the release's own pull request, raise the number in `.claude-plugin/plugin.json` and in the README's Status, and rename `## Unreleased` in `CHANGELOG.md` to the new number. 2. Merge it once `Tests` is green: that makes the version available. |
| Last release found by | The newest commit on `main` that changed the version: `git log -1 --format='%H %cs' -G'"version":' <remote>/main -- .claude-plugin/plugin.json`. Its `version` is the number. |
| Arrival checked by | `gh api -H 'Accept: application/vnd.github.raw+json' "repos/mariastellini/buildhand/contents/.claude-plugin/plugin.json?ref=main" --jq .version` shows the new number. |

## Notes for buildhand

- The project is text, so its tests check the text: that the plugin's manifest files are
  well-formed, that the settings starter and the GitHub instructions cover every stage and
  priority, and that links between files work. They cannot show that an instruction works
  when followed. The `Tests` workflow runs the same command; add new checks to
  `tests/run.py`.
- This repository is the buildhand plugin itself. The copy of buildhand that runs in a
  session is the installed one, not the files in this checkout, so a change here takes
  effect only after a new version is released and the plugin is updated.
- **Releasing a version** is done with `/buildhand:release`, and needs the owner's explicit word; accepting a task
  is not enough. Until then, leave the version number alone and list a change people would notice in
  `CHANGELOG.md`, under `## Unreleased`. The first version that contains this command is still released by a task
  of its own.
- This repository's tasks and pull requests are written to be read by anyone. Keep private
  information out of them.
