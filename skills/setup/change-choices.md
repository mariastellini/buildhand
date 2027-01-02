# Changing the choices

How setup lets the person change what was chosen before. Follow this on every run where
`docs/buildhand.md` already names a tracker when the run starts, after the first checklist and
before fixing anything else that is missing.

**Checks 1 to 4 of the checklist come first.** git, the GitHub sign-in and the repository have to
work, with issues switched on, or the Jira connector there and the recorded project readable. If
only the recorded tracker cannot be reached, follow [When the old tracker cannot be
reached](move-tasks.md#when-the-old-tracker-cannot-be-reached), unless a move is unfinished: then go to
section 1, which sends you on to finish it. If anything else does not work, ask no
choices and resume no switch: go back to [`SKILL.md`](SKILL.md).

Most choices are only a line in `docs/buildhand.md`. A few decide how tasks are shown or
found, so changing one also means updating every open task. That is a **switch**. Changing where
tasks are kept gives each one a new ticket in the new place. That is a **move**, and
[`move-tasks.md`](move-tasks.md) has its steps.

These rules hold throughout. The blocked mark stands outside the first two: it is not a choice, and setup
corrects it without asking, on closed tasks too, in step 5d of [`SKILL.md`](SKILL.md). A move
has its own beside them:

- **Nothing is changed before the person says yes** to a list of everything that will
  change: no file, no task, no board.
- **Only open tasks that carry the task marker are updated.** On GitHub, an issue a stranger
  opened is not a task, even with buildhand's label: leave it as it is, and say how many
  there are. Finished and dropped tasks stay exactly as they are, with one exception: if the
  person chooses to take buildhand's cards off a board left behind, theirs come off too. Every
  ticket that is not buildhand's stays as it is.
- **A switch keeps parents and their parts together.** Leave `## Parts`, `## Part of` and the sub-issues as
  they are, and never change the work type of a parent that is an Epic.
- **A switch or a move that has started is finished before anything else.** Until then no task can be
  filed or continued.
- **Tasks on GitHub stay in the repository that holds the code.** Moving them to another repository
  is not possible. If the person asks, say so.

## 1. Look for something unfinished

Look in `docs/buildhand.md`, in this order:

1. **A section `## Unfinished switch` with a row Kind that says `move`:** a move stopped part-way. Ask
   no choices. Finish it with section 5 of [`move-tasks.md`](move-tasks.md#5-finish-a-move-that-stopped).
2. **Any other section `## Unfinished switch`:** say that an earlier switch stopped part-way, from
   what to what, and that it has to be finished first. Ask no choices. Go to
   [section 5](#5-finish-a-switch-that-stopped).
3. **No such section, but a row Board setup:** setting up the board stopped part-way. Finish
   it with steps 1 and 5 of [`github-board.md`](github-board.md). If it cannot be finished (the
   permission is not given, or the board is gone, closed or cannot be changed), or the person
   would rather not, go to section 2 **with the row still in place**, and say that no task can be
   filed or continued until the board is finished, they change to another board or to labels, or the
   tasks move to Jira.
4. **Neither:** go to section 2.

After finishing a move, follow [After a move](SKILL.md#after-a-move) instead of what comes next here. After
finishing anything else, say so, and ask whether they also want to go through the choices now. On a yes go to
section 2. Otherwise go back to setup.

## 2. Go through every choice

Take the choices below one at a time, in this order. For each, say what it is in a few
words, show the **current answer as the one already filled in**, and let the person keep it
or change it. Offer "keep" first. Skip only the choices that do not apply to the tracker and
the display in use. Write nothing yet.

| Choice | Applies to | Setting in `docs/buildhand.md` | If it changes |
|---|---|---|---|
| Where tasks are kept: GitHub Issues or Jira | every project | Tracker | a move |
| Which Jira project | Jira | Site, Site id (`cloudId`), Project key | a move |
| Labels or a project board | GitHub Issues | Stages and priorities shown with | a switch |
| Which board | a board | Board owner, Board number, Board link | a switch |
| How the board's columns match the stages | a board | Stage field, Stage map | a new match |
| How the board's priorities match | a board | Priority field, Priority map | a new match |
| How the project's statuses match the stages | Jira | Stage map | a switch |
| How the project's priorities match | Jira | Priority map | a switch |
| The task marker | Jira | Task marker | a switch |
| How the project is run | every project | Run command | its row only |
| How the project is tested | every project | Test command | its row only |
| The base branch | every project | Base branch | its row only |
| How changes are merged | every project | Merge method | its row only |
| How changes reach people | every project | Merging puts changes live, How changes reach people, Who gets them, Version number, Steps to release, Last release found by, Arrival checked by | its row only |
| The project description | every project | none: it has [a file of its own](../../reference/project-description.md) | its file only |

How bugs are marked is not in the table, because it is not a choice. On GitHub it is always the label
`bug`. In Jira it follows from the marker and the project: when the marker or a map changes, work it out
again as in step 5c of [`SKILL.md`](SKILL.md). While the marker is itself the label `bug`, there is no such
row.

Notes on single choices:

- **An answer that was never given** (still in angle brackets, or "not yet decided"): show it as
  not decided, and offer to settle it now or leave it.
- **Where tasks are kept, and which Jira project.** Describe the two trackers as in step 4 of
  [`SKILL.md`](SKILL.md). If either answer changes, settle the new place and what moves with sections 1
  and 2 of [`move-tasks.md`](move-tasks.md) now. Then skip the other choices about the display, the
  board, the maps and the marker, which were settled there, and go on with how the project is run.
- **Labels or a project board.** With no such setting, the current answer is labels. Describe
  the two as in step 5a of [`SKILL.md`](SKILL.md). If they change to a board, go through
  steps 1 to 4 of [`github-board.md`](github-board.md) now, which settle which board and both
  matches, so do not ask those again. If they change to labels, the questions about the board
  no longer apply.
- **Which board.** To change it, go through steps 1 to 4 of
  [`github-board.md`](github-board.md) in the same way. If the recorded board is gone or
  closed it cannot be kept: say so, and ask them to choose another board, or labels. If its
  setup is unfinished, say that with the current answer.
- **The board's columns and priorities.** To change a match, check the permission (step 1 of
  [`github-board.md`](github-board.md)), then agree it with step 4 there, for the board in
  use. Its limits hold.
- **Jira's statuses.** Read the project again. Follow "Mapping stages to statuses" in
  [`SKILL.md`](SKILL.md), starting from the current map, and point out any status added since
  last time. Never match an open stage (the first six) to a status in Jira's Done category,
  nor Done or Dropped to one outside it: buildhand would lose track of which tasks are open.
  If an open parent is an Epic, the statuses for Building, Done and Dropped have to exist for Epics too.
- **The task marker.** It is never the label `bug`, which marks bugs. If that is the current
  marker, say so and recommend another instead of keeping it: as long as it stays, bugs are not marked.
  A new marker must not already be in use for anything else, or buildhand
  would take over tickets that are not its own, including those of another repository that uses
  buildhand in the same project. Search the project for tickets that carry the new marker but not
  the current one. **Refuse the new marker if any of them is open, or has no `## Stage` section:**
  explain why and ask for another. Finished or dropped ones with `## Stage` are fine: they may be
  this project's own, from before an earlier change. Search again just before step A. Say that
  finished tasks keep the old marker, so buildhand will no longer list them. Another work type can have
  other fields, so after the switch step 5d of [`SKILL.md`](SKILL.md) checks Jira's flag again.
  **Refuse a work type as the new marker while an open parent is an Epic:** that parent could not carry it.
  Name the parents, and say that a label works now, or a work type once they are closed.
- **Run and test commands.** Try a new command before recording it, and say what happened. If
  the automated test workflow runs the old test command, say so and offer to update it too.
- **The base branch.** Check that the new one exists on GitHub. If the automated test workflow
  names the old one, say so and offer to update it too. Pull requests already open still aim
  at the old one: name any that belong to a task.
- **How changes are merged.** Offer only the ways the repository allows:
  `gh repo view <owner/name> --json mergeCommitAllowed,rebaseMergeAllowed,squashMergeAllowed`.
- **How changes reach people.** These rows are one choice, with [a section of its
  own](../../reference/releasing.md#what-is-recorded). Show [the answer that
  counts](../../reference/releasing.md#which-answer-counts) in plain words, also if it is not in this checkout
  yet. If none is settled, say so, and offer to settle it now or leave it. To settle or change it, follow [Asking
  for it](../../reference/releasing.md#asking-for-it), and write the section with the yes in section 3.
- **The project description.** Show the one that counts. If a part is missing, say that it is not settled, and offer
  to do it now with [Asking for it](../../reference/project-description.md#asking-for-it), or to leave it. To change
  one that is there, follow [Changing it](../../reference/project-description.md#changing-it). Agree the text
  now, and write the file with the yes in section 3.

**If this leaves a board behind** (from a board to labels, or to another board), ask there
and then what should happen to the old one. Nothing is filled in for this question:

- **Leave it as it is.** Its cards stay, and buildhand no longer updates them.
- **Take buildhand's cards off it.** This covers the cards of every buildhand task in this
  repository, finished and dropped ones included. Say how many there are of each: first look up who
  opened them, as [Taking cards off a board](#taking-cards-off-a-board) says, and count only those of
  the owner and collaborators. If a lookup fails, say so and stop here. Nothing has changed yet.
  Other cards, and the board itself, always stay. The tasks are not affected.

Do not offer to take cards off a board that is gone, closed or cannot be changed by this
person: it is left as it is.

## 3. Say what will change, and get one yes

**If the tasks move,** use section 3 of [`move-tasks.md`](move-tasks.md#3-say-what-will-move-and-get-one-yes)
instead of this one. It sends you back here for single points.

**If every answer was kept,** say that no setting changes, change nothing here, and go back to setup,
which can still correct blocked marks. If the **Board setup** row is there, say again that tasks stay
blocked until the board is finished.

**If any change is more than "its row only" or "its file only",** first read the open tasks with the Search
operation, using the current settings. This only reads. On GitHub, if the lookup of an author
**fails**, stop here and say so: a task left out by mistake would be lost in the change. Work
out each one's stage and priority:

- **Stage:** `## Stage` on the ticket. If that section is missing, the stage its label shows,
  or Captured if there is none.
- **Priority:** where it is kept today. With labels, the priority label. With a board,
  `## Priority`. In Jira, the ticket's priority, read through the current priority map.

If a task has no priority, or more than one could be meant (two priority labels, or two
buildhand priorities that share one Jira priority), ask the person which it is. In Jira, do this
only if the priority map is changing.

If an open ticket's `## Stage` says Done or Dropped, its last move stopped part-way and no other
command can finish it. Name it, leave it out of the open tasks, and **offer to finish closing it**
as part of the yes below. If they decline, it stays as it is, and they have to close it themselves.

Then show one list of everything that will change, and **wait for a yes**:

- each setting, with its old and new answer, and in Jira how bugs are marked, if that changes, with the
  reason;
- the number of open tasks that will be updated, and what changes on each: text added to or
  removed from the ticket, labels put on or taken off, a card, a status, a priority, a marker;
- what will be added to the repository or the board, as agreed in step 3 or 4 of
  [`github-board.md`](github-board.md), or the labels that are missing;
- each open ticket already marked Done or Dropped that will be closed;
- the project description, if its text changes. **Also if tasks move or the task marker changes, and the one that
  counts is not in the file yet:** it is written there now, because buildhand no longer finds finished tasks
  afterwards;
- what happens to a board that is left behind, and how many cards come off it: how many of open
  tasks, and how many of finished and dropped ones;
- that finished and dropped tasks otherwise stay as they are;
- the sentence in the introduction of `docs/buildhand.md` that invites editing it by hand, if a
  switch will replace it (step A);
- for a switch, that no task can be filed or continued until it is finished, and that no other
  session should be working on a task meanwhile.

This is the only yes. On a no, change nothing.

On the yes, in this order:

1. Finish closing the tickets they agreed to close, leaving `## Stage` as it is. First take off each
   one's blocked mark with Mark blocked. On GitHub, then take off any stage label and close the issue:
   `gh issue close <number> --reason completed` for Done, `--reason "not planned"` for Dropped. In Jira,
   use Move for that stage. Step 5d of [`SKILL.md`](SKILL.md) corrects the tasks that were waiting for
   it.
2. Change the rows of the choices marked "its row only", and the test workflow if they agreed
   to that. Write the project description if it is in the list. Touch nothing else.
3. If the person is keeping the same board and only a match changed: write `## Priority` on any
   open task that lacked it, as answered above, then do step 6 of
   [`github-board.md`](github-board.md). That marks the board as unfinished, updates the open
   tasks' cards and clears the mark.
4. If there is a switch, go to section 4 below. Several changes that need a switch are made in
   one.

## 4. Make the switch

Do steps A to F **in this order**. Each says what to check first, so that it can be repeated
safely after stopping. Do not start a step before the one above it is finished for **every**
open task. As soon as B, C, D or E is finished, write the letter of the next one in the **Next
step** row.

At the start of each step, search for the open tasks again. On GitHub that is every open issue
with the task marker that the owner or a collaborator opened, whatever the display, found
as [Lists of issues](../../reference/github-authors.md#lists-of-issues) says, except an original and one
whose `## Stage` says Done or Dropped. In Jira, leave out the same ones, and search by the **Find
tickets by** row if the record has one, otherwise by the marker. Never include a ticket without
`## Stage` that carries only a new marker: it is not buildhand's. On GitHub, if the lookup of an
author fails, stop and leave the section in place: running setup again carries on from there.

If a task appeared since the switch started and lacks a stage or priority that step B would have
written, do step B for it first; in Jira, ask the person for its priority. If a task left out
because it says Done or Dropped turns up, name it at the end and offer to close it.

Setup may create, edit and move here although a switch is unfinished. Post no `[buildhand]`
comment: no task's stage or priority has changed. This is an exception to the rule on
comments in [`../../reference/rules.md`](../../reference/rules.md).

### Step A. Record the switch

Check: if `docs/buildhand.md` has a section `## Unfinished switch`, this is already done.

**In one save, before changing anything else anywhere,** write all of these to
`docs/buildhand.md`:

1. **The new choices, in their usual places.** On GitHub, set the row **Stages and priorities
   shown with** (add it if it is missing), and replace everything below that table, up to the
   next `##` heading, with the part of [`starter/buildhand.md`](starter/buildhand.md) for the
   new display, filled in as agreed. This also replaces any **Board setup** row left by a board
   that was never finished. For a board, add the **Board setup** and **Board view** rows described
   in step 6 of [`github-board.md`](github-board.md), filled in for the new board. For a new board,
   write `not created yet` as its number and its link. In Jira, set the marker, the maps and the row
   **Bugs marked with**, as worked out for the new ones (add it if it is missing, and leave it out if the
   marker stays the label `bug`).
2. **The introduction,** if it still says "Edit it by hand, or run `/buildhand:setup` again.":
   replace that sentence with the ones in the introduction of
   [`starter/buildhand.md`](starter/buildhand.md), from "To change anything under Tracker".
3. **What they replace,** in this section, directly above `## Tracker`. Keep only the rows that
   apply:

   ```markdown
   ## Unfinished switch

   Setup is changing how tasks are shown or found, and has not finished. Until it has, no
   task can be filed or continued. Run `/buildhand:setup` again to finish.

   | Setting | Value |
   |---|---|
   | From | `labels`, `board` or `jira` |
   | To | <the new choice in a few words; for a new board, its title> |
   | Old board | <owner>, number <number> |
   | Cards on the old board | `leave` or `remove` |
   | Find tickets by | <if the marker is changing: the old marker; from one work type to another, the old or the new one> |
   | Old marker | <the old marker, if it is changing> |
   | Old stage map | <Captured = ..., and so on for all eight stages, if it is changing> |
   | Old priority map | <Urgent = ..., Next = ..., Soon = ..., Someday = ..., if it is changing> |
   | Next step | B |
   ```

### Step B. Write the stage and the priority on every open task

This makes sure nothing is lost when the old way is removed. For each open task, read the
ticket, then use Edit description once if anything is missing or different:

- `## Stage`: keep it. If it is missing, add the stage worked out as in
  [section 3](#3-say-what-will-change-and-get-one-yes), with today's date.
- `## Priority`, straight after `## Stage`, as one line:
  - **From labels:** the task's priority label decides, even if the section says something
    else. With no such label, or several, write the person's answer from section 3; when
    finishing a switch that stopped, keep the section if there is one.
  - **From a board:** keep the section. It is already the truth. If it is missing, write the
    person's answer from section 3.
  - **In Jira, only if the priority map is changing:** the priority the **old** map gives for
    the ticket's Jira priority.

If a priority cannot be told, ask the person. Change no label, card, status or marker yet.

From here to the end of the switch, what is written under `## Stage` and `## Priority` is the
truth. In Jira with an unchanged priority map, there is no `## Priority` and nothing to do about
priorities in any step.

### Step C. Show every open task the new way

First prepare what it needs, then set each task, skipping whatever is already right. Remove
nothing that belongs to the old way yet, except where a ticket can only hold one value.

- **To a board:** do step 6 of [`github-board.md`](github-board.md), with the title in the **To**
  row for a new board. It creates or completes the board, sets a card for every open task and
  removes the **Board setup** and **Board view** rows. If they are already gone, only set the cards
  again.
- **To labels:** read the repository's labels and create those of the twelve that are missing,
  as in step 5a of [`SKILL.md`](SKILL.md). Then give each open task the label for its stage and
  the label for its priority, and take off any other stage or priority label it carries.
- **In Jira,** for each open ticket and only for what is changing:
  1. the marker: add the new label, or change the work type. If the settings now mark bugs with the
     label `bug`, also use Set kind on each task whose `## Kind` says Bug. Leave an old label on for now;
  2. the status: use Move for the stage in `## Stage`;
  3. the priority: the one the new map gives for `## Priority`.

### Step D. Check every open task

Read all the open tasks again and compare each with its `## Stage` and `## Priority`: one card,
in the right column and with the right priority; or exactly one stage label and one priority
label; or the right marker, status and priority in Jira. Repeat step C for any that is not
right. If one cannot be made right, stop, say which and why, and leave the section in place.
**Never go on while a task is not shown the new way.**

### Step E. Remove the old way

Check each item before removing it, and skip what is already gone.

- **From labels:** on each open task, take off the stage and priority labels it carries, and
  only those: `gh issue edit <number> --remove-label "<label>"`. Keep the task marker, `blocked` and every
  other label. That includes `bug`. Do not delete the labels from the repository:
  finished tasks still carry them.
- **To labels:** remove the `## Priority` section from each open task. The label holds the
  priority from now on, and the section would go out of date.
- **Cards on the old board is `remove`:** follow
  [Taking cards off a board](#taking-cards-off-a-board). With `leave`, do nothing.
- **In Jira,** on each open ticket: remove the `## Priority` section if the record has an **Old
  priority map** row. If the settings now mark bugs with the work type `Bug`, use Set kind on each
  task whose `## Kind` says Bug: not before this step, because until now a ticket may still be found by
  its old work type. Then, last, take off each label named in the **Old marker** row, the one in
  the **Find tickets by** row after any other, because the ticket is found by it. If that label is
  `bug` and the settings now mark bugs with it, leave it on each task whose `## Kind` says Bug. An old work type
  needs nothing.

### Step F. Clear the record

Read `docs/buildhand.md` and check that it describes only the new choice. Then, last of all,
remove the whole `## Unfinished switch` section.

Tell the person how many open tasks are now shown the new way, and what was done with the old
board if there was one. Name any open ticket that was left out because it says Done or Dropped,
and offer to finish closing it as in section 3. Then go back to setup.

## 5. Finish a switch that stopped

The person already said yes to this switch. Say what is left and carry on; do not ask the
choices again.

1. Read the section `## Unfinished switch`. The new choices are in their usual places in the
   same file.
2. If the switch is to a board, or takes cards off one, check the permission as in step 1 of
   [`github-board.md`](github-board.md). If it is not given, follow
   [If the new choice cannot be used](#if-the-new-choice-cannot-be-used).
3. If the board's number is `not created yet`, it may have been created just before the stop.
   List the owner's boards, leaving out the one in the **Old board** row. If one has the title in
   the **To** row, show its number and link and ask whether it is the one setup was creating. If
   so, record its number and link instead of creating another. If they say it is not, agree
   another title that no board has, and write it in the **To** row.
4. In [section 4](#4-make-the-switch), go to the step named in **Next step** and carry on from
   there to step F, in order.

## If the new choice cannot be used

This is for a switch that stops for a reason that running it again will not change. For a move, follow
[If the move cannot go on](move-tasks.md#if-the-move-cannot-go-on) instead.

- GitHub refuses to create the board, the new board is gone, closed or cannot be changed, or the
  person does not give the permission for boards;
- Jira refuses the new marker, has no way to move a ticket to the status the new map gives, or
  refuses a change because permission is missing.

Say what happened. Every task's stage and priority is safe. First finish step B if it is
not finished. Then ask the person to choose again, and get a yes to the new list:

- **Another new choice:** write it in its usual place, as step A says, and in the **To** row. Keep
  the other rows. In Jira, if the marker that could not be used was a label, add it to the **Old
  marker** row, so that it comes off again; if it was a work type, add it to **Find tickets by**
  only when that row already names a work type.
- **Back to what it was:** write the old choice in its usual place, as step A says, and turn the
  record round: **From** and the old rows now name the choice that could not be used. In Jira the
  old marker, stage map and priority map are all in the record: write them back from there, and
  put the ones that could not be used in their rows. **Find tickets by** stays as it is. Leave out
  **Old board** if no board was created; otherwise cards on it are `leave`.

Set **Next step** to C, in the same save, and carry on from there. The fields and matches of a
board are not in the record: agree them with steps 2 to 4 of [`github-board.md`](github-board.md),
also when going back to an old board. To go back to the board in the **Old board** row, ignore what
those steps say about leaving it out.

If only the **old** board cannot be reached or changed, that never holds up a switch: leave its
cards, say so, do the rest of step E, and go on to step F.

## Taking cards off a board

This takes off only the cards of issues in this repository that carry the task marker and
that the owner or a collaborator opened. It changes no issue. List those issues, open and
closed, with their cards:

```
gh api graphql --paginate -f owner='<repository owner>' -f name='<repository name>' -f query='
query($owner: String!, $name: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) {
    issues(first: 50, after: $endCursor, labels: ["<task marker>"]) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number state author { login __typename }
        projectItems(first: 100, includeArchived: true) {
          nodes { id project { number owner { ... on User { login } ... on Organization { login } } } }
        }
      }
    }
  }
}'
```

Leave out the issues of strangers, as [Is this person
trusted?](../../reference/github-authors.md#is-this-person-trusted) says, with `__typename` as
the type, and say how many cards stay for that reason. **If a lookup fails,** do not count that
person as a stranger here: stop, take off no cards, and leave the `## Unfinished switch` section in
place. Running setup again carries on from there. Of the rest, keep only the cards whose
`project` has both the owner and the number in the **Old board** row of the record, and make sure that is not
the board now in use. Take each off:

```
gh project item-delete <old board number> --owner <old board owner> --id <card id>
```

Then list them again. None of those should be left on the old board. Never use `gh project delete`, and
never remove a card that is not in this list.
