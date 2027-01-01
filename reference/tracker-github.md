# GitHub Issues

How to carry out the seven tracker operations with GitHub Issues, through the GitHub
command-line tool (`gh`). Tasks are issues in the same repository as the code.

## Before the first call

- **The tool.** `gh` must be installed and signed in (`gh auth status`). If it is not,
  stop and tell the person to run `/buildhand:setup`.
- **The settings.** From `docs/buildhand.md` you need the repository (`owner/name`) and
  the task marker. Pass `--repo <owner/name>` on every call.
- **A task's key** is its issue number, written `#12`.

## How GitHub shows a task

GitHub issues are only open or closed, so labels carry the rest. Setup creates them.

| What | How it is stored |
|---|---|
| The marker | the label `buildhand` |
| The stage | exactly one label from the table below, while the issue is open |
| The priority | exactly one of `priority: urgent`, `priority: next`, `priority: soon`, `priority: someday` |
| "A blocks B" | a line `- #A` under `## Blocked by` in B's description |

| Stage | Issue state | Stage label |
|---|---|---|
| Captured | open | `stage: captured` |
| Briefing | open | `stage: briefing` |
| Ready to build | open | `stage: ready to build` |
| Building | open | `stage: building` |
| Checking | open | `stage: checking` |
| Ready to accept | open | `stage: ready to accept` |
| Done | closed as completed | none |
| Dropped | closed as not planned | none |

Every stage has its own label, so on GitHub the board always shows the exact stage. The
`## Stage` section on the issue is still written and is still the truth if the two
disagree.

Refuse to edit, move, comment on or link an issue that does not carry the `buildhand`
label. Say which issue and why.

## The link to the tracker

The repository's address followed by `/issues`, such as
`https://github.com/<owner>/<name>/issues`. Take the address from
`gh repo view <owner/name> --json url`. Add no label or search to the link: it opens the
whole issue list, which shows open issues first.

## The operations

**Create.** `gh issue create` with the title, the description from a file
(`--body-file`), and three labels: `buildhand`, `stage: captured` and the priority label.
Return the issue number and its link.

**Read.** `gh issue view <number> --json number,title,body,state,stateReason,labels,comments,url`.
The stage label gives the status, the priority label the priority. Read the blockers from
`## Blocked by` in the body, and look up each one's state.

**Edit description.** `gh issue edit <number> --body-file <file>` with the full
description. Always read first and send the whole text back with one section changed.

**Move.** Change the labels and the state together:

- To any open stage: `gh issue edit <number> --remove-label "<old stage label>" --add-label "<new stage label>"`.
  Reopen the issue first if it was closed.
- To Done: remove the stage label, then `gh issue close <number> --reason completed`.
- To Dropped: remove the stage label, then `gh issue close <number> --reason "not planned"`.

If a stage label does not exist in the repository, stop and suggest running
`/buildhand:setup` again. Do not create labels from here.

**Comment.** `gh issue comment <number> --body "<the line>"`. The line starts
`[buildhand]`.

**Link.** To record that A blocks B, add `- #A` under a `## Blocked by` heading at the end
of B's description (create the heading if it is missing), using Edit description. A
blocker is open while issue A is open.

**Search.** `gh issue list --label buildhand` with further filters:

- open tasks: `--state open`
- by stage: `--label "stage: ready to accept"`
- by priority: `--label "priority: urgent"`
- what is next: list open tasks and order them urgent, next, soon, someday, oldest first

Add `--json number,title,labels,createdAt` to read the results.

## Pull requests

A task's pull request lives in the same repository. In its description, refer to the task
as `Refs #<number>`. Do not write "Closes" or "Fixes": the issue is closed by the Move
operation at Acceptance, after the person accepts, not by the merge.

## If something is missing

- `gh` reports it is not signed in, or lacks permission on the repository: stop and tell
  the person what it said. Do not try another route.
- Issues are switched off for the repository: stop and tell the person to switch them on
  in the repository's settings.
