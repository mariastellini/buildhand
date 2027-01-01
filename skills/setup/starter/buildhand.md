# buildhand settings

This file tells buildhand how this repository works. Every buildhand command reads it
first. Edit it by hand, or run `/buildhand:setup` again.

## Tracker

Setup keeps the block for the tracker in use and removes the other.

### GitHub Issues

| Setting | Value |
|---|---|
| Tracker | `github` |
| Repository | `<owner>/<name>` |
| Task marker | label `buildhand` |

Each stage and each priority is shown by a label of its own, so there is nothing to map.

### Jira

| Setting | Value |
|---|---|
| Tracker | `jira` |
| Site | `<your-site>.atlassian.net` |
| Site id (`cloudId`) | `<filled in by setup>` |
| Project key | `<KEY>` |
| Task marker | label `buildhand` |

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

## Notes for buildhand

<Anything particular to this project that a builder should know: a slow test to skip
locally, a service that must be running, a file that must not be changed.>
