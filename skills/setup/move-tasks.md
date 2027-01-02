# Moving the tasks to another tracker

How setup takes a project's tasks from GitHub Issues to Jira, from Jira to GitHub Issues, or from
one Jira project to another. Follow this only when [`change-choices.md`](change-choices.md) or
[`SKILL.md`](SKILL.md) sends you here.

A **move** gives each task a new ticket in the new place, then closes the old one. The **old place**
is the tracker, and in Jira the project, recorded before the move. The **new place** is the one the
tasks go to. A moved task's old ticket is its **original**. On GitHub, tasks are always in the
repository that holds the code, so moving them to another repository is not possible: if the person
asks for that, say so.

These rules hold throughout:

- **Nothing is changed before the person says yes** to the list in section 3: no file, no ticket, no
  label, no board.
- **Nothing in the old place is changed until every new ticket has been checked** and the settings
  name the new place. The one exception is closing an open ticket already marked Done or Dropped, when the
  person agreed to that.
- **Only this project's open tasks move.** Finished and dropped ones stay as they are: no new ticket, no
  link, no edit. On GitHub, an issue a stranger opened is never read, moved or closed, whatever its label:
  say how many there are. Another project's tasks are never touched.
- **A move that has started is finished before anything else.** Until then no task can be filed or
  continued.
- **Use the operations in [`../../reference/tracker.md`](../../reference/tracker.md) for both
  places,** each with the file and the settings of its own place. Setup may create, edit and move
  tickets although a move is unfinished.
- **The blocked mark goes with the task, and never holds up a move.** If it cannot be set or removed, say so
  and carry on. Whenever a step closes a new ticket, first take its blocked mark off, as Mark blocked does
  for a finished task. Step 8 does it for the originals.
- **Send each change once.** If a call fails or its answer is lost, read what is there before sending
  it again. If a tracker refuses because of too many requests, wait as long as it asks.
- Post no comment on any ticket. What happened is written in the tickets' descriptions.

Values in `<angle brackets>` are for you to fill in.

## 1. Settle the new place

Everything about the new place is settled before its first ticket is made. This section only reads
and asks. Where it sends you to another file, settle the answers there, but do not write, create or
ask for a yes there: bring the answers back here.

1. **Can it be used?**
   - **GitHub Issues:** issues are switched on (`gh repo view --json hasIssuesEnabled`). The account
     signed in to `gh` counts as trusted, as [Is this person
     trusted?](../../reference/github-authors.md#is-this-person-trusted) says: buildhand would
     ignore tasks filed by any other account.
   - **Jira:** the Atlassian connector is there and the project can be read. Find out, with the
     connector's `discover` tool if nothing is listed directly, whether the person may create, edit,
     move (transition) and link tickets there. Look also at which fields the project requires on a
     new ticket. If one is required that buildhand does not fill in, ask what to put in it on every
     new ticket.

   If something is missing, say what, give the steps as in [`SKILL.md`](SKILL.md), and offer to try
   again or to keep the tasks where they are. If you cannot find out about a permission, say so and go on.
2. **Can the old place be changed?** The person needs to be able to edit and close tickets there. On
   GitHub, the account signed in to `gh` must be trusted there. If not, say so and stop. (This does not
   apply to a switch without the old tasks.)
3. **How tasks are shown there.** For GitHub Issues, labels or a project board: step 5a of
   [`SKILL.md`](SKILL.md), and for a board steps 1 to 4 of [`github-board.md`](github-board.md). For
   Jira, the stage map, the task marker and the priority map: step 5b of [`SKILL.md`](SKILL.md). For
   either, what the blocked mark needs: point 1 of step 5d there.
   Settle these afresh, even if they were recorded for an earlier tracker. Never match an open stage
   (the first six) to a status in Jira's Done category, nor Done or Dropped to one outside it.
4. **Does it already hold buildhand tasks?** Search the new place, open and closed, for tickets with
   the marker settled above (the label `buildhand` on GitHub). Leave out
   [originals](../../reference/rules.md#tasks-that-have-moved) and strangers' issues. If there are
   any, **say how many there are, with up to five titles, and ask whose they are:**
   - **This project's,** from before: they join the moved ones. Keep the marker.
   - **Another project's, or some of each:** they are kept apart by a different task marker. Ask for
     one, such as `buildhand-<project name>`: a label on GitHub, a label or work type in Jira, and
     never the label `bug`. Search for it, and refuse it if any ticket already carries it.
     The tickets already there are not touched.

   Never decide this yourself, and go no further without an answer.
5. **How bugs are marked there.** Once the marker and the maps are settled, work this out as in step 5c of
   [`SKILL.md`](SKILL.md). It is not a question. In Jira, a field settled in point 1 counts as one that
   buildhand fills in.

## 2. Find out what moves

This only reads. Take the old place's settings from `## Tracker` in `docs/buildhand.md`.

1. **The open tasks.** List them with Search. **Every one of them moves:** if the person wants to
   leave one out, explain that it can be dropped before the move or after it. On GitHub, if the
   lookup of an author **fails**, stop here and say so: a task left out by mistake would be lost.
2. **The finished and dropped ones** stay. Count them, and do not offer to bring them.
3. **Tickets whose state and stage disagree.** For an open one marked Done or Dropped, offer to finish
   closing it, as in section 3 of [`change-choices.md`](change-choices.md). Either way it stays. For a
   closed one in an open stage, ask whether the work goes on: if so it moves as an open task, and if not
   it stays as it is, and counts as finished.
4. **Each one's stage and priority,** worked out as in section 3 of
   [`change-choices.md`](change-choices.md). In Jira, always ask when one Jira priority could mean two
   of buildhand's.
5. **What each one waits for,** as the old place's file says, full links under `## Blocked by` included.
   Leave out what is finished: a task that is Done or Dropped no longer blocks, even if its ticket is still
   open. Write down a task that is moving too by its key, and anything else by its full link: it stays where
   it is. On GitHub, the rule under Link in
   [`../../reference/tracker-github.md`](../../reference/tracker-github.md) says whether a closed issue
   still blocks: one that a stranger opened and closed themselves does.

   **Parents and parts** move like any other task and stay together. Write down how each part ended that is
   already Done or Dropped: it stays where it is.
6. **Comments that count and are not yet in the description.** Read every comment that counts, not only
   the latest: on GitHub those of the owner and collaborators, as
   [Comments](../../reference/github-authors.md#comments) says, and in Jira everyone's. Leave out those
   starting with `[buildhand]` and those the description already reflects. If a lookup fails, stop and
   say so.
7. **The branch** of each open task that has one. A parent never has one: do not look for it.
   Nor does a task whose `## Brief` has a section `### Outside changes`. Whatever the Brief says, keep every line
   about an outside change in `## Change` as it is. If `## Change` has a pull request,
   [check whose it is](../../reference/github-authors.md#pull-requests) first. If a lookup fails, stop and
   say so. **If it may not be used, the task has no branch,** whatever `## Change` says. Otherwise, if there
   is a **Branch** line, keep it. If not, take the branch of the pull request from
   `gh api "repos/<owner/name>/pulls/<number>" --jq .head.ref`. With no pull request either, look on this
   computer and in the repository for a branch that starts with the task's key in lower case, without
   `#`, and a hyphen, such as `12-`. Use it only if no pull request from it is refused, as
   [Branches](../../reference/github-authors.md#branches) says. **Never use a branch or a working copy that
   another task names under `## Change`,** in either place: this task then has no branch, or its working copy
   gets a name that no folder in `.buildhand/work/` has.
8. **What cannot come along.** Attachments and pictures kept in Jira stay on the original. In Jira, so do
   links other than `Blocks`. A tracker can also limit a description's length: Jira takes at most
   32,767 characters, GitHub 65,536. If a text is too long, ask the person what to leave out, never
   the Brief: the full text stays on the original.
9. **The ways through Jira's statuses.** A project may not allow every change of status. Changing one
   follows "Move" in [`../../reference/tracker-jira.md`](../../reference/tracker-jira.md). Find out now,
   only by reading, as much as you can:
   - **If the tasks go to Jira:** whether a new ticket can reach the status of each stage in use. Look at
     the changes offered on tickets that are already there, in the status a new ticket starts in and in
     those on the way.
   - **If they leave a Jira project:** whether each original can reach the status for Dropped, or else the
     one for Done. Look at the changes offered on it now, and on other tickets in the project, in the
     statuses on the way.

   Follow the routes found here in steps 3, 5 and 8, and look for them again after a stop.

   If a new ticket has no way to a stage's status, have the person choose another status for that stage,
   within the limits in section 1, or change the project themselves, before going on. If an original has no
   way, say in section 3 that it will stay open unless the person changes that. If you cannot see the whole
   way, say that there too.

## 3. Say what will move, and get one yes

**First, if the tasks go from Jira to GitHub, find out who can read the repository:**
`gh repo view <owner/name> --json visibility --jq .visibility`. If it says `PUBLIC`, or the lookup fails,
**warn before anything else.**
Say that anyone will be able to read these tasks: their titles, descriptions with any names in them,
priorities, the comments added to them, and the address of every Jira site that the copied text links to,
such as those under `## Moved from`. **Name each of these sites.** **List the title of every task that would
be copied.** Then ask whether to go ahead, and **wait for a clear yes to this question.** Without one,
change nothing anywhere, and offer to keep the tasks where they are. If it says `INTERNAL`, say that
everyone in the organisation will be able to read them.

Then show one list of everything that will change, and **wait for a yes:**

- from where to where;
- every task that moves, with its key, title and stage;
- **how many finished and dropped tasks stay,** unchanged, and that their history stays only in the old
  tracker: if that is ever shut down, it is gone;
- that each gets a new key, and keeps its title, description, stage, priority and the tasks it waits on,
  and that a bug stays a bug;
- which tasks are parents, that their parts stay with them, and that parts already finished stay behind and
  are listed with a link. If the tasks go to Jira, say of each parent whether it can be an Epic there, and if
  not, why;
- that comments stay on the original, and how many will be added to descriptions first;
- what stays behind, from point 8 above, any task that waits on a ticket that does not move, and any change
  of status in Jira that could not be checked;
- what will be added in the new place: labels, or a board and its parts;
- how bugs are marked there, and why;
- this project's tasks that are already there, and how open ones will be shown;
- each of those that waits for a task that moves: its link will be replaced by one to the new ticket;
- the pull requests that get a note with the new key;
- that each original is closed with a link to its new ticket and loses buildhand's marker. Its blocked
  mark goes too. If the originals are on a public repository, add that the links show the address of the Jira site to anyone;
- for a board left behind, what happens to it, asked as in section 2 of
  [`change-choices.md`](change-choices.md);
- the settings that change, with any other choices changed in this run;
- the project description, if it has to be written to the file, as section 3 of
  [`change-choices.md`](change-choices.md) says;
- each ticket already marked Done or Dropped that will be closed;
- that no task can be filed or continued until the move is finished, and that no other session should
  be working on a task meanwhile.

On a no, change nothing. On the yes, do points 1 and 2 of the list "On the yes" in section 3 of
[`change-choices.md`](change-choices.md). Then look for a different task marker, if one was chosen,
once more: if a ticket carries it by now, ask for another. Then go to section 4.

## 4. Make the move

Do steps 1 to 9 **in this order**. Do not start a step before the one above it is finished for
**every** task. As soon as a step is finished, write the number of the next one in the **Next step**
row. Each step can be repeated safely: look at what is there, and skip what is already right.

**If Old tasks says `leave behind`, never read or change anything in the old place, even if it can be
reached again.** Do every step except 8, so that 9 follows 7, and only for the rows that have a new key. With
no such rows, steps 3, 4, 5 and 7 have nothing to do.

**A row that says `left behind` is never touched,** in any step: its task has no new ticket. The one
exception is when step 5 finds that it has one after all.

### Step 1. Record the move

**In one save, before changing anything else anywhere,** write this section to `docs/buildhand.md`,
directly above `## Tracker`. Leave `## Tracker` as it is. If a section `## Unfinished switch` is there
already, because the old tracker could not be reached, this one replaces it.

```markdown
## Unfinished switch

Setup is moving this project's tasks to another tracker, and has not finished. Until it has, no
task can be filed or continued. Run `/buildhand:setup` again to finish.

| Setting | Value |
|---|---|
| Kind | `move` |
| From | <tracker, and repository or Jira project> |
| To | <tracker, and repository or Jira project> |
| Old tasks | `move`, `leave behind` or `call off` |
| Tasks already in the new place | `none`, `another project's`, or `join:` and their keys |
| Public copy agreed | `yes`, `no` or `not needed` |
| Required Jira fields | <field = value, or `none`> |
| New board title | <its title, or `none`> |
| Old board | <owner>, number <number>, or `none` |
| Cards on the old board | `leave` or `remove` |
| Next step | 2 |

| Original | New ticket | Stage | Priority | Waits on | Original closed |
|---|---|---|---|---|---|
| <old key> | `-` | <stage> | <priority> | <old keys or full links, or `-`> | `-` |

### Old place

<the tables and maps under `## Tracker`, copied as they are>

### New place

<the tables and maps for the new place, filled in as settled>
```

- **The tasks' table** has one row for every task that moves, oldest first, and no titles. **New
  ticket** is `-`, then `creating`, then the new key, or `left behind`. **Original closed** is `-`, then
  `yes`, `yes, not all copied`, or `left open`.
- **New place** is the block of [`starter/buildhand.md`](starter/buildhand.md) for the new tracker and
  display, without its `###` and `####` headings. For a new board, write `not created yet` as its number
  and its link. For any board, add the **Board setup** and **Board view** rows described in step 6 of
  [`github-board.md`](github-board.md).
- **From here on, take the settings of both places from this record,** not from `## Tracker`. Wherever
  another file says to read or write the tracker's settings, use **New place** or **Old place**.

### Step 2. Make the new place ready

- **Labels:** create those that are missing of the twelve in step 5a of [`SKILL.md`](SKILL.md), with
  the marker recorded in **New place**.
- **A board:** do step 6 of [`github-board.md`](github-board.md), reading and writing the settings in
  **New place**. Use **New board title** for a new board. If the number is `not created yet` and this
  step may have been started before, first look for a board with that title among the owner's, and ask
  whether it is the one setup was creating.
- **GitHub, with labels or a board:** also the label `bug`, if it is missing.
- **Jira:** nothing to create. Confirm that every status and priority in the maps is still there. If bugs are
  marked with the work type `Bug`, confirm that it can still be used. If not, write the label `bug` in
  **New place** instead, and say so.

If the record says `join:`, show every open task already in the new place the way just settled: if its
stage or priority is not written where the new place keeps it, work it out as in section 3 of
[`change-choices.md`](change-choices.md), then give it its label, card, status and priority. If
its `## Kind` says Bug, give it its mark too, with Set kind. Change nothing else on it.
If Jira does not let one reach its status, leave it and name it at the end. With `another project's`, touch none of the tickets already there.

### Step 3. Make a ticket for every task

Take the rows one at a time, from the top, and skip those that have a new key or say `left behind`. For
each:

1. **If the row says `creating`,** a ticket may have been made just before a stop.
   [Look for it](#looking-for-a-ticket-made-just-before-a-stop) before anything else.
2. **Read the original** with Read, which on GitHub finds out first who opened it, and all its comments
   that count.
3. **Write the description** for the new ticket, outside the repository. Do not change the original.
   Start from the original's description, asked for as Markdown, and keep every section, with these
   changes:
   - **The task's text, with the three parts of a bug report, and `## Kind`:** as they are, apart from the
     references below. If there is no `## Kind`, add none: the task still counts as an idea.
   - `## Stage`: as it is, with its date. If it is missing, or is not the stage in the record, write the
     stage in the record with today's date.
   - `## Priority`: only if the new place is a board, straight after `## Stage`, with the priority from
     the record. Otherwise leave it out.
   - `## Part of`: as it is. Step 4 changes the key.
   - `## Parts`: as it is, except for each part that is Done or Dropped, which gets no new ticket. Write the
     full link to it instead, and how it ended: `- <full link>: Done`. Keep the line
     `Not all parts are made yet.` if it is there.
   - `## Blocked by`: leave it out. Step 4 writes what the task waits on.
   - `## Blocked mark`: leave it out. It is about the flag on the original.
   - **Comments** that count and are not yet reflected: add each as one line under
     `## Briefing notes`, in a list headed **Comments from before the move:**, with who wrote it, what it
     says in full or faithfully shortened, and its link.
   - **Names, if Public copy agreed is `yes`:** leave the writer's name out of those lines. Also take it
     off every other line under `## Briefing notes` that reports a comment, such as one from an earlier move,
     in that list or under **Settled**. If you are not sure whether a name there is a writer's, take it
     off. Change no other section for this.
   - `## Change`: if the task has no branch, as point 7 of section 2 says, take out any **Branch** and
     **Working copy** lines. If it has one, add these two lines, unless they are there already:

     ```markdown
     Branch: `<branch name>`
     Working copy: `<the old key, in the form used for the folder, such as 12, or the name chosen in that point>`
     ```

   - **References to what stays,** such as a finished task or, going to Jira, a pull request: write the full
     link instead, by the rule in [Changing a reference](#changing-a-reference).
   - `## Moved from`, at the end: a list of links, one on each line, and nothing else. **The first is the
     original.** After it come the links the original has under its own `## Moved from`, in the same order, so
     that every earlier key can still be found. Never copy a `## Moved to` section.
4. **Write `creating`** in the row's **New ticket**, and save.
5. **Create the ticket** in the new place with Create: the same title, this description, the
   marker, the priority and the kind in `## Kind`, plus the **Required Jira fields**. The link
   under `## Moved from` has to be there from the start. Send it once.
6. **Write the new key in the row at once,** before anything else.
7. **Show its stage** with Move, without rewriting `## Stage`. If that is refused, or there is no way to
   the status, go on with the next row: step 5 comes back to it.

If Create is refused, nothing was made: put `-` back. If the reason is one that trying again will not
change, follow [If the move cannot go on](#if-the-move-cannot-go-on).

#### Looking for a ticket made just before a stop

List every ticket in the new place that carries the new marker, open and closed, with its description (on
GitHub, only those of the owner and collaborators). Do not limit the list by date. The one you want has
exactly the original's link as the first under `## Moved from`, is not an original itself, and its key is in
no other row and not among **Tasks already in the new place**.

- **One:** write its key in the row, and go on from point 7.
- **None:** wait a minute and look once more, because a new ticket can take a moment to be listed. If
  there is still none, it was not made: carry on from point 2.
- **More than one:** write down the oldest. Step 5 deals with the others.

#### Changing a reference

What the person approved must keep its meaning, so change a key or a number in a task's text only if **both**
are true:

- **The words around it clearly make it a task, an issue or a pull request,** such as "waits for #12" or "see
  SHOP-12". An order number such as `#1042`, a version or a heading is not one.
- **It is in the record, or a lookup in the old place finds it.** On GitHub, look up only its author and link,
  as [Who opened an issue](../../reference/github-authors.md#who-opened-an-issue) does; that also finds pull
  requests.

**If in any doubt, leave the text as it is.** Match whole keys only: `SHOP-1` is not part of `SHOP-12`. Change
nothing inside another link, and nothing under `## Moved from`, in branch names or in working copies.

### Step 4. Set the links

Only now does every task have a new key. For each row:

1. **What it waits for.** For each old key in **Waits on** whose row has a new key, use Link with the two new
   keys, and for a full link to a task that is already in the new place, use Link with its key. For any other
   full link, or a key left behind, add `- <full link>` under `## Blocked by`: never link to a ticket in the
   old place. The tasks already had these links, so ask nothing about them. Skip what is already there.
2. **Keys in the text.** Replace each reference to an original, its key or its full link, with the new
   ticket's key, by the rule in [Changing a reference](#changing-a-reference). For a row left behind, write
   the original's full link. **An agreed split under Settled** names the parts already made, and the tasks
   whose links change: replace every one of those keys, so that no part is made twice. If the two Jira
   projects have the same key, on two sites, write the new ticket's full link instead of its key.
   **Under `## Parts` and `## Part of`,** replace every key that has a new ticket, and leave the links to
   finished parts as they are. If a part's parent was left behind, take `## Part of` out: the part is now a
   task of its own.
   **Leave a link to a comment on an original as it is.** In a link with its own text, replace only the
   address, with the new ticket's full link, and never the text.
3. **The blocked mark.** Use Mark blocked on the new ticket. **With `leave behind`,** a full link to the old place
   counts as blocking, here and in step 5: do not look it up, and ask nothing.
4. **Parents.** Once points 1 to 3 are done for every row, use Mark parent for each parent, then Set parent
   for each of its parts that has a new ticket. If the new place cannot show one, it stays an ordinary ticket
   that lists its parts: say why, and go on. Both skip what is already right, so this can be repeated.

### Step 5. Check every new ticket

Read each new ticket again, and its original with all its comments that count. (With `leave behind`, compare
with the record alone.) Compare:

- the title, and every section of the description apart from the changes in steps 3 and 4. The
  formatting may differ between trackers; the words may not, above all in an approved Brief;
- the comments. Add any that is not reflected in the new ticket yet, such as one written since it was made,
  as in step 3;
- the stage, in `## Stage` and as the new place shows it, and the priority;
- `## Kind`, the same as on the original or missing on both, and the mark of a bug, which has to fit it. If the
  mark does not, use Set kind. **A mark that the tracker refuses does not stop the move:** say so and go on.
  Step 5c of [`SKILL.md`](SKILL.md) comes back to it afterwards;
- everything it waits on, in either form step 4 allows: a link between the tickets, or the full link under
  `## Blocked by`. What is Done or Dropped is left out, as in section 2. If what it waits on has changed since
  the record was written, correct **Waits on** and the links. Then the link under `## Moved from`;
- `## Parts` and `## Part of`: every part of the original is there, with its new key, or with a full link and
  how it ended. A parent is in Building and has no pull request. What the tracker refuses to show does not
  stop the move;
- the blocked mark, now that its links are right;
- the marker, and that the ticket is open.

Put right what is not. Then check the whole:

- **No row is without a new key,** except one marked `left behind`. Do steps 3 and 4 for any that is.
- **No two tickets in the new place come from the same original.** List them as in [Looking for a
  ticket](#looking-for-a-ticket-made-just-before-a-stop). If there is a second one for a row, keep the one
  in the record. Tell the person, close the other as dropped, or with the status for Done if there is no way
  to that one, then take the marker off it, **even if it cannot be closed**. If the row says `left behind`,
  write the ticket's key there instead, and do step 4 and this check for it. Do step 4 again for every row
  that waits on it too, and then take out the full link to its original. Do the same for its parent and its
  parts, and give a part back the `## Part of` that step 4 took out.
- **No open task is missing from the record.** (Not with `leave behind`.) Search the old place again. If one
  appeared since, show it, with the warning in section 3 if it applies, and ask for a yes. On a yes, add a row
  for it and do steps 3 to 5 for it. On a no, add a row that says `left behind`, and name it at the end.

**Never go on while a task has no new ticket, or has one that does not match.** If one cannot be made
right, stop, say which and why, and leave the record in place. Running setup again comes back here.

**If Jira does not let a ticket reach the status of its stage,** name the change that is missing, and offer to:

- wait while the person allows that change in the project;
- choose another status for that stage, within the limits in section 1. Write it under **New place**, then do
  this step again for every ticket;
- follow [If the move cannot go on](#if-the-move-cannot-go-on).

### Step 6. Change the settings

In one save, replace everything under `## Tracker` in `docs/buildhand.md`, up to the next `##` heading,
with what is under **New place**, adding the starter's `###` and `####` headings back, and write 7 as the
next step. Keep the record. From now on the new tickets are the tasks.

### Step 7. Note the new keys

For each task with a pull request in `## Change`,
[check whose it is](../../reference/github-authors.md#pull-requests). If it may not be used, leave it
alone: continue refuses it later. Otherwise list its [comments](../../reference/github-authors.md#comments),
and unless a trusted one says so already, post this, with the new key and no link:

```
gh pr comment <number> --repo <owner/name> --body "[buildhand] This change now belongs to task <new key>."
```

Change nothing else on the pull request, its branch or its title.

If the record says `join:`, look at what each open task that was already in the new place waits for. Where that
is an original in the record, use Link with the new key, then Unlink for the original. Do not ask again: the
person agreed to it in section 3, and it is the same task.

### Step 8. Close the originals

**The old board first,** while its issues still carry the marker. If the record says `remove`, follow
[Taking cards off a board](change-choices.md#taking-cards-off-a-board), with the marker in **Old place**.
If that board cannot be reached or changed, leave its cards and say so.

Then take the rows one at a time. **Only a row with a new key:** never close an original without one. Skip a
row whose **Original closed** is not `-`. Find the original by its key, which also works after its marker is
gone. On GitHub, if it is no longer a trusted person's issue, leave it, write `left open` and say so.

1. **Read it and its comments that count once more.** Compare them with the new ticket, and bring over, as
   in step 3, whatever a person added or changed that is not there yet. If that changes `## Kind`, use Set kind
   on the new ticket. Bring over too, as in step 4,
   anything it waits for that was added late. If a lookup fails, stop and say so. **If Public copy agreed is
   `no`, copy nothing.** If there was something to bring over, write `yes, not all copied` in point 5. **If
   a comment is brought over to a task that is Ready to build or later,** name it now and again in step 9,
   and say that it may change the approved Brief.

   **If someone closed it during the move,** name the task and ask whether its new ticket should be finished
   or dropped too. That is so if it is closed, had no `## Moved to` when you read it, and was closed after
   its new ticket was created; if you cannot tell when, ask as well. Ask before point 2. **Until the person
   says yes, the new ticket stays open.** On a yes, it is Done only if it has `## Acceptance`, and otherwise
   Dropped: follow "Before a task is dropped" in
   [rules.md](../../reference/rules.md#before-a-task-is-dropped), then rewrite `## Stage` and use Move.
2. **Take its blocked mark off,** whether it is open or already closed, and whatever it waits for: on GitHub
   the label `blocked`, in Jira only a flag with buildhand's note, and the note. Add `## Moved to` at the end
   of its description, with the full link to the new ticket. Change nothing else in the text.
3. **Close it,** unless it is closed already. On GitHub, take off the stage and priority labels it carries,
   then `gh issue close <number> --reason "not planned"`. In Jira, move it to the status the old stage map
   gives for Dropped, without adding a label. If there is no way to that one, use the status for Done.
   **If it was closed already on GitHub, check the reason**
   (`gh issue view <number> --json stateReason`). Unless it is `NOT_PLANNED`, reopen it, then close it with
   the right one, as Move in [`../../reference/tracker-github.md`](../../reference/tracker-github.md) says.
4. **Take the marker off, last.** On GitHub, and in Jira when it is a label, remove that label and no
   other. When it is a Jira work type, change the ticket to the project's ordinary task work type.
   Otherwise leave the mark of a bug on the original, and never change its `## Kind`.
5. Read it back, and write `yes` under **Original closed**.

If one cannot be changed or closed, follow [If the move cannot go on](#if-the-move-cannot-go-on).

### Step 9. Clear the record

Check that `## Tracker` describes only the new place and, unless **Old tasks** says `leave behind`, that no
row with a new key has `-` under **Original closed**.

Tell the person how many tasks moved, each one's old and new key, the link to the new tracker, and what
stayed behind, with the number of finished and dropped tasks. Count those again in the old place, by its
marker and without the originals (not with `leave behind`). **List the originals that are still open,** by
key and with their new tickets if they have one. **Before closing one that has a new ticket, the person has
to add `## Moved to` with the link to it** at the end of its description, if it is not there: without it,
tasks waiting for it would be released too early. **Name those marked `yes, not all copied`,** with their
links: what was added there late is only on the original. Say that `/buildhand:continue <new key>` carries
on with a task. On GitHub, name the strangers' issues and comments that were left out, with how many and a
link, as [github-authors.md](../../reference/github-authors.md) says. After a stop, count the comments seen
in this run, and say so. Tell them all this before the record is removed, without waiting for a reply.

Then, last of all, remove the whole `## Unfinished switch` section, and go to
[After a move](SKILL.md#after-a-move), which says what comes next.

## 5. Finish a move that stopped

The person already said yes to this move, and that covers finishing it: once the checklist is shown, go on
without asking again, except where this section or a step asks. Say from where to where, how many tasks have
their new ticket, and what is left. Ask none of the choices again. Read the record. **Old tasks** says what
to do:

- **`call off`:** go to [Calling the move off](#calling-the-move-off), and do nothing else here.
- **`leave behind`:** check that the new place can be used, as in point 1 of section 1. Then go to point 3.
- **`move`:** check that both places can be used, as in points 1 and 2 of section 1. Then go to point 1.

If the old place is needed and cannot be reached, follow [When the old tracker cannot be
reached](#when-the-old-tracker-cannot-be-reached). For anything else that is missing, say what, and offer
to try again or to follow [If the move cannot go on](#if-the-move-cannot-go-on).

1. If the tasks go from Jira to GitHub and **Next step** is 8 or lower, look up again who can read the
   repository. If it says `PUBLIC` or the lookup fails, and **Public copy agreed** is not `yes`, give the
   warning in section 3, say that the tickets already made can be read too, that names already copied will
   be taken out of them but GitHub keeps earlier versions of an edited issue, which readers can open, and
   wait for a clear yes before copying anything more. If it says `INTERNAL`, say that everyone in the
   organisation will be able to read them, and go on. If it is not public and that row says `no`, write
   `not needed` there: step 8 then copies as usual.
2. If you had to ask: on that yes, write `yes` in that row. Then take the writers' names out of what was
   already copied, as in step 3, and leave them out of what step 8 brings over. **Without it, copy nothing
   more from Jira:**
   - **Next step is 5 or lower:** stop here. Offer to go on once the repository is no longer public, or to
     call the move off.
   - **Next step is 6, 7 or 8:** write `no` in that row and go on. Step 8 then closes the originals without
     bringing anything over.
3. In [section 4](#4-make-the-move), go to the step named in **Next step**, and carry on from there to
   step 9, in order.

## When the old tracker cannot be reached

For example, the connector is not there, the Jira project is gone or may no longer be read, or issues are
switched off. git, the GitHub sign-in and the repository still have to work. Say in plain words why it
cannot be reached and how to put it right, as in points 4 to 5b of [`SKILL.md`](SKILL.md). Then offer:

- **Try again,** once they have put it right. Recommend this.
- **Switch without the old tasks.** Say what that means: the old tasks stay where they are, unchanged, and
  buildhand no longer knows them. Nothing in their branches or pull requests is lost, but those tasks have
  to be filed again. **Go on only after a clear yes to exactly this.**
- **Stop for now,** and change nothing.

**To switch without the old tasks,** ask which new place, settle it with section 1 (without point 2), show
what will change and wait for a yes. Then make the move with **Old tasks** set to `leave behind` and no
rows for tasks.

**If a move has already started,** say also how many tasks have their new ticket: those are complete and
stay. After the same clear yes:

1. For each row that says `creating`, [look for its ticket](#looking-for-a-ticket-made-just-before-a-stop).
   If there is one, write its key.
2. **In one save,** write `leave behind` under **Old tasks** and `left behind` in every row that has no new
   key. If **Next step** is 8, make it 9.
3. Go to the step named in **Next step**, and carry on.

## If the move cannot go on

This is for a move that stops for a reason that running it again will not change, such as a permission
that is refused. Say what happened, and that every task is safe. Offer to put the cause right and run
setup again. If that is not possible:

- **If Next step is 6 or lower,** offer to call the move off. Nothing in the old place has changed. Say how
  many new tickets will be closed, and that on a public repository what was copied stays readable to anyone.
- **If it is higher and the new place cannot be reached,** follow
  [When the new place is gone](#when-the-new-place-is-gone).
- **If it is higher and the new place can be reached,** the new tickets are the tasks, and the move cannot
  be called off. For originals that cannot be changed or closed, offer to finish without them. On a yes,
  write `left open` under **Original closed** in their rows, and carry on with the rest.

### When the new place is gone

This is for a new place that cannot be reached any more after the settings name it. Say why it cannot be
reached, and **always offer to try again first,** now or by running setup again later. Until then no task can be
filed or continued. **Only if the person says that it is gone for good,** or that they cannot get back into it,
offer to give up the move. On GitHub, first look up (not with `leave behind`)
[who opened](../../reference/github-authors.md#who-opened-an-issue) each original without `yes`. **Leave a
stranger's exactly as it is, and one whose author cannot be looked up,** and name it. Then name:

- the originals that are **still open,** those without `yes` under **Original closed**: if the person goes back
  to the old place, these are the tasks again. **Say which of them will be edited, and which opened again;**
- the originals **already closed,** with their new keys: the work on those has to be filed again, and the text
  from before the move is still on the original;
- **the task marker** in **Old place**, to choose again on going back there, so that the open ones are found.

Say that whatever was written only in the new place is lost, and that if it ever comes back, the same tasks
will be there as well, so they would exist twice. **On a clear yes to exactly this:**

1. For each of the originals named as still open, except those to leave as they are, undo what a stop may
   have left half done: take out its `## Moved to` section, put the marker back, open it again, and show the
   stage and priority in the record, each only if needed. Skip this with `leave behind`. If the old place
   cannot be changed now, say which originals the person has to look at themselves.
2. Remove the whole `## Unfinished switch` section.
3. The recorded tracker is now one that cannot be reached: offer to
   [switch without the old tasks](#when-the-old-tracker-cannot-be-reached), to the old place or another one.
   Running setup again offers the same.

Without that yes, change nothing and keep the record.

### Calling the move off

On the yes, and before closing anything, write `call off` under **Old tasks**. From then on, only finish
calling off, even if the cause has been put right. Change nothing in the old place.

**If the new place cannot be reached or searched,** now or at any point below, keep the record and stop. Say
why, and that running setup again finishes calling off. Until then no task can be filed or continued.
**Only if the person says that the new place is gone for good,** or that they cannot get back into it, offer
to finish without it:

- Name every row that may have left a ticket there, by its old key: those that say `creating`, and those with
  a new key whose ticket is not closed yet, with that key.
- Say that these tickets cannot be closed, and that if the new place ever comes back, they have to be closed
  there by hand before any task is moved to it, or those tasks would be there twice.
- **On a clear yes to exactly this,** remove the whole `## Unfinished switch` section. Without one, keep it.

Otherwise:

1. For each row that says `creating`, [look for its ticket](#looking-for-a-ticket-made-just-before-a-stop).
   If there is one, write its key. If not, put `-` back.
2. For each row with a new key that does not say `called off` yet: close the new ticket as dropped, or with
   the status for Done if there is no way to that one. Then **take the marker off it, even if it cannot be
   closed,** so that a later move does not find it. Skip what is already done. Then add `, called off` after
   the key, or `, called off, still open` if it could not be closed.
3. Look once more, in the same way, for a ticket with the link of any original in the record. Close any you
   find like the others.
4. Leave alone the labels, the board and the tasks that were already there. Name the tickets that are still
   open or still carry the marker, so that the person can put that right. Last of all, remove the whole
   `## Unfinished switch` section.

The old tasks carry on as before, and the person can choose another place. Go to
[After a move](SKILL.md#after-a-move).
