# buildhand settings

This file tells buildhand how this repository works. Every buildhand command reads it
first. To change anything under Tracker, run `/buildhand:setup` again rather than editing it
here: setup also updates the open tasks. The rest can be edited by hand or through setup.

## Tracker

Setup keeps the block for the tracker in use and removes the other.

### GitHub Issues

| Setting | Value |
|---|---|
| Tracker | `github` |
| Repository | `<owner>/<name>` |
| Task marker | label `buildhand` |
| Stages and priorities shown with | `labels` or `board` |
| Bugs marked with | label `bug` |

Setup keeps the part below for the display in use and removes the other. With no display
setting, buildhand uses labels.

#### Shown with labels

Each stage and each priority is shown by a label of its own, so there is nothing to map.

#### Shown on a board

The board is a GitHub Project. Tasks are still issues in the repository; the board only
shows them. Changing a card by hand, its column or its priority, does not change the task.

| Setting | Value |
|---|---|
| Board owner | `<login>` |
| Board number | `<number>` |
| Board link | `<link to the board view>` |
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

### Jira

| Setting | Value |
|---|---|
| Tracker | `jira` |
| Site | `<your-site>.atlassian.net` |
| Site id (`cloudId`) | `<filled in by setup>` |
| Project key | `<KEY>` |
| Task marker | label `buildhand` |
| Bugs marked with | work type `Bug`, or label `bug` if the project cannot use that type |
| Blocked flag | field `<customfield_...>`, option `Impediment`; or `none: <why>` |

**Stage map.** Which status on the board shows each stage. Several stages may share a
status; the exact stage is always written on the ticket under `## Stage`.

| Stage | Status |
|---|---|
| Captured | `To Do` |
| Briefing | `In Progress` |
| Ready to build | `In Progress` |
| Building | `In Progress` |
| Checking | `In Progress` |
| Ready to accept | `In Progress` |
| Done | `Done` |
| Dropped | `Done`, with label `dropped` |

**Priority map.**

| buildhand | Jira priority |
|---|---|
| Urgent | `Highest` |
| Next | `High` |
| Soon | `Medium` |
| Someday | `Low` |

## Repository

| Setting | Value |
|---|---|
| GitHub repository | `<owner>/<name>` |
| Base branch | `main` |
| Merge method | squash |
| Run command | `<how to start the project>` |
| Test command | `<how to run the tests>` |
| Automated checks | `<workflow name>`, on every pull request |

## Releasing

How accepted changes reach the people who use the project. `/buildhand:release` follows this. Setup keeps only the
rows that apply.

| Setting | Value |
|---|---|
| Merging puts changes live | `yes`, `no` or `not yet decided` |
| How changes reach people | <one or two plain sentences, or `no way yet`> |
| Who gets them | <which people, as a group, without names> |
| Version number | <where it is kept and how it goes up, or `none`> |
| Steps to release | <1. the first step; 2. the next step, done by the person> |
| Last release found by | <where to see what was really released last, and which commit that was> |
| Arrival checked by | <how to see that people have it> |
| Confirmed | <YYYY-MM-DD HH:MM> UTC |

## Notes for buildhand

<Anything particular to this project that a builder should know: a slow test to skip
locally, a service that must be running, a file that must not be changed.>
