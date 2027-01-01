# GitHub Issues

How to carry out the seven tracker operations with GitHub Issues, through the GitHub
command-line tool (`gh`). Tasks are issues in the same repository as the code.

## Before the first call

- **The tool.** `gh` must be installed and signed in (`gh auth status`). If it is not,
  stop and tell the person to run `/buildhand:setup`.
- **The settings.** From `docs/buildhand.md` you need the repository (`owner/name`) and
  the task marker. Pass `--repo <owner/name>` on every `gh issue` and `gh label` call.
- **A task's key** is its issue number, written `#12`.

## The display: labels or a board

GitHub issues are only open or closed, so something else shows each task's stage and
priority. The setting **Stages and priorities shown with** in `docs/buildhand.md` says what:

| Setting | Stage and priority are shown by |
|---|---|
| `labels`, or no such setting | labels on the issue |
| `board` | a card on a project board: the stage is its column, the priority a field on it |

Either way the task is an issue, with its number, link and comments. A **board** is a
GitHub Project. It only displays tasks, and is never a tracker itself. Use only the display
in the settings, and never both.

These hold for both displays:

| What | How it is stored |
|---|---|
| The marker | the label `buildhand` |
| "A blocks B" | a line `- #A` under `## Blocked by` in B's description |
| The open stages (Captured to Ready to accept) | the issue is open |
| Done | the issue is closed as completed |
| Dropped | the issue is closed as not planned |

The `## Stage` section on the issue is always written, and is the truth if the display
disagrees.

Refuse to edit, move, comment on or link an issue that does not carry the `buildhand`
label. Say which issue and why.

### With labels

Setup creates the labels. An open task has exactly one stage label and exactly one priority
label: `priority: urgent`, `priority: next`, `priority: soon` or `priority: someday`.

| Stage | Stage label |
|---|---|
| Captured | `stage: captured` |
| Briefing | `stage: briefing` |
| Ready to build | `stage: ready to build` |
| Building | `stage: building` |
| Checking | `stage: checking` |
| Ready to accept | `stage: ready to accept` |
| Done | none |
| Dropped | none |

Every stage has its own label, so the issue list always shows the exact stage.

### With a board

From `docs/buildhand.md` you also need the board's owner and number, the stage field, the
priority field, the stage map and the priority map. The marker is the only label buildhand
uses: never add a stage or priority label.

- **The stage** is shown by the card's option in the stage field. Several stages may share
  a column, so never work out the stage from the card: read `## Stage`.
- **The priority** is shown by the card's option in the priority field. It is also written
  on the issue, so that it survives a card being removed:

  ```markdown
  ## Priority
  Next
  ```

  The section comes straight after `## Stage`. To work out a task's priority:
  1. If the card's option is the one the priority map gives for the priority on the issue,
     the issue is right.
  2. If the card has a different option that is in the map, someone changed it on the
     board. Take the priority that option stands for (the first in the map, if several
     share it), and correct `## Priority` the next time you write the description.
  3. Otherwise (no card, no option set, an option not in the map, or a priority field
     recorded as `none`), take the one on the issue.

## The link to the tracker

The repository's address followed by `/issues`, such as
`https://github.com/<owner>/<name>/issues`. Take the address from
`gh repo view <owner/name> --json url`. Add no label or search to the link: it opens the
whole issue list, which shows open issues first.

With a board there is a second link, to the board. It is recorded in `docs/buildhand.md` as
the board link. Show it next to the link to the tracker, never instead of it.

## The operations

Edit description, Comment and Link are the same for both displays. Create, Read, Move and
Search differ, and are described once for each.

**Edit description.** `gh issue edit <number> --body-file <file>` with the full
description. Always read first and send the whole text back with one section changed.

**Comment.** `gh issue comment <number> --body "<the line>"`. The line starts
`[buildhand]`.

**Link.** To record that A blocks B, add `- #A` under a `## Blocked by` heading at the end
of B's description (create the heading if it is missing), using Edit description. A
blocker is open while issue A is open.

### With labels

**Create.** `gh issue create` with the title, the description from a file
(`--body-file`), and three labels: `buildhand`, `stage: captured` and the priority label.
Return the issue number and its link.

**Read.** `gh issue view <number> --json number,title,body,state,stateReason,labels,comments,url`.
The stage label gives the status, the priority label the priority. Read the blockers from
`## Blocked by` in the body, and look up each one's state.

**Move.** Change the labels and the state together:

- To any open stage: `gh issue edit <number> --remove-label "<old stage label>" --add-label "<new stage label>"`.
  Reopen the issue first if it was closed.
- To Done: remove the stage label, then `gh issue close <number> --reason completed`.
- To Dropped: remove the stage label, then `gh issue close <number> --reason "not planned"`.

If a stage label does not exist in the repository, stop and suggest running
`/buildhand:setup` again. Do not create labels from here.

**Search.** `gh issue list --label buildhand --limit 1000` with further filters. Without
`--limit` only the first 30 are returned.

- open tasks: `--state open`
- by stage: `--label "stage: ready to accept"`
- by priority: `--label "priority: urgent"`
- what is next: list open tasks and order them urgent, next, soon, someday, oldest first

Add `--json number,title,labels,createdAt` to read the results.

### With a board

**Create.**

1. [Look up the board](#looking-up-the-board). If that fails, or the board has no option
   for Captured or for the priority, stop before creating anything.
2. Add `## Priority` to the description, straight after `## Stage`. Create the issue:
   `gh issue create` with the title, the description from a file (`--body-file`) and the
   one label `buildhand`.
3. [Set the card](#setting-the-card) to the column for Captured and to the priority.

Return the issue number and its link. If step 3 fails, the task is still captured: say that
its card is missing from the board and why. Do not create the issue again. The next Move
adds the card.

**Read.** `gh issue view <number> --json number,title,body,state,stateReason,labels,comments,url`,
then [look up the card](#looking-up-the-card). The card's column is the status. Work out
the priority as described under [the display](#with-a-board). Read the blockers from
`## Blocked by` in the body, and look up each one's state. If the card is missing, say so
and carry on: the next Move adds it.

**Move.** `## Stage` has already been rewritten when a Move starts. Then:

1. Look up the board and the card. If the board has no option for the new stage, stop and
   suggest running `/buildhand:setup` again. Do not add columns from here, and do not
   choose another one.
2. Put the issue in the right state, **before** touching the card, and only if it is not
   already in it:
   - an open stage: `gh issue reopen <number>`;
   - Done: `gh issue close <number> --reason completed`;
   - Dropped: `gh issue close <number> --reason "not planned"`.

   Closing an issue that is already closed changes nothing, not even the reason. If it is
   closed for the wrong reason, reopen it, then close it with the right one.
3. If step 2 changed the state, wait ten seconds. A project's own automation moves the card
   of a closed issue to Done by itself, a moment later, even when the task was dropped. Let
   it happen first, so that step 4 has the last word.
4. [Set the card](#setting-the-card) to the column for the new stage and to the priority.
   That adds the card back if it was missing.

**Search.** This returns every open task with its description and its card's column and
priority. `--paginate` fetches every page, so nothing is cut off:

```
gh api graphql --paginate -f owner='<repository owner>' -f name='<repository name>' -f stageField='<stage field>' -f priorityField='<priority field>' -f query='
query($owner: String!, $name: String!, $stageField: String!, $priorityField: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) {
    issues(first: 50, after: $endCursor, labels: ["buildhand"], states: [OPEN], orderBy: {field: CREATED_AT, direction: ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title url state stateReason createdAt body
        projectItems(first: 50, includeArchived: true) {
          nodes {
            project { id number url }
            stage: fieldValueByName(name: $stageField) { ... on ProjectV2ItemFieldSingleSelectValue { name } }
            priority: fieldValueByName(name: $priorityField) { ... on ProjectV2ItemFieldSingleSelectValue { name } }
          }
        }
      }
    }
  }
}'
```

Among an issue's `projectItems`, use only the one whose `project.id` is this board's. Then
filter the results yourself:

- **open tasks:** all of them
- **by stage:** read `## Stage` in each `body`. Never filter by column: several stages may
  share one, and a card can be out of date. A task with no `## Stage` is Captured. For Done
  or Dropped, write `states: [CLOSED]` in the query instead
- **by priority:** work it out for each task as described under
  [the display](#with-a-board)
- **what is next:** order open tasks Urgent, Next, Soon, Someday, oldest first

A task whose card is missing is still in the results, because the search starts from the
issues.

## Working with cards

### Looking up the board

This gives the ids needed to set a card. It works the same whether a person or an
organisation owns the board.

```
gh api graphql -f boardOwner='<board owner>' -F boardNumber=<board number> -f stageField='<stage field>' -f priorityField='<priority field>' -f query='
query($boardOwner: String!, $boardNumber: Int!, $stageField: String!, $priorityField: String!) {
  repositoryOwner(login: $boardOwner) {
    ... on ProjectV2Owner {
      projectV2(number: $boardNumber) {
        id url closed viewerCanUpdate
        stage: field(name: $stageField) { ... on ProjectV2SingleSelectField { id options { id name } } }
        priority: field(name: $priorityField) { ... on ProjectV2SingleSelectField { id options { id name } } }
      }
    }
  }
}'
```

If the board is not found, is closed, or `viewerCanUpdate` is false, stop and say so.

### Looking up the card

```
gh api graphql -f owner='<repository owner>' -f name='<repository name>' -F number=<issue number> -f stageField='<stage field>' -f priorityField='<priority field>' -f query='
query($owner: String!, $name: String!, $number: Int!, $stageField: String!, $priorityField: String!) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      state stateReason
      projectItems(first: 100, includeArchived: true) {
        nodes {
          id isArchived
          project { id number url }
          stage: fieldValueByName(name: $stageField) { ... on ProjectV2ItemFieldSingleSelectValue { name optionId } }
          priority: fieldValueByName(name: $priorityField) { ... on ProjectV2ItemFieldSingleSelectValue { name optionId } }
        }
      }
    }
  }
}'
```

The card is the entry whose `project.id` is the board's `id`. Ignore cards on other boards.
No such entry means the card is missing.

When the priority field is recorded as `none`, leave the `priority:` line and
`$priorityField` out of these queries, and do not set a priority on the card.

### Setting the card

1. **Find it or add it.** If the card is missing:
   `gh project item-add <board number> --owner <board owner> --url <issue link> --format json --jq .id`.
   It prints the card's id. If the card is archived, bring it back:
   `gh project item-archive <board number> --owner <board owner> --id <card id> --undo`.
2. **Set the stage, then the priority,** one call each:

   ```
   gh project item-edit --id <card id> --project-id <board id> --field-id <field id> --single-select-option-id <option id>
   ```

   The option is the one the stage map or the priority map names. Match its name exactly
   against the board's options to get its id.
3. **Read it back.** Wait five seconds (ten if the task is now Done or Dropped) and look up
   the card again. The board's automation can change a card just after it is added, or
   after its issue is closed or reopened, and can close an issue when its card moves.
   Confirm the column, the priority, and the issue's `state` and `stateReason`.
4. **If something is different,** correct it (the issue's state first, as in Move, then the
   card) and read it back again. After three corrections, stop and tell the person what
   does not hold. The likely cause is the board's own automation, under **Workflows** in
   the board's menu: **Item closed**, or **Sync with issue status**.

Never report a card as moved that you did not see in its column.

## Pull requests

A task's pull request lives in the same repository. In its description, refer to the task
as `Refs #<number>`. Do not write "Closes" or "Fixes": the issue is closed by the Move
operation at Acceptance, after the person accepts, not by the merge.

## If something is missing

- `gh` reports it is not signed in, or lacks permission on the repository: stop and tell
  the person what it said. Do not try another route.
- With a board, GitHub says the sign-in lacks the `project` permission: ask the person to
  run `gh auth refresh -h github.com -s project` themselves, wait, then carry on from the
  step that failed. Say what was already saved on the issue. Never switch to labels instead.
- The board, one of its fields or a column in the maps no longer exists: stop, name it, and
  suggest running `/buildhand:setup` again.
- Issues are switched off for the repository: stop and tell the person to switch them on
  in the repository's settings.
