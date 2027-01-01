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
  name the new place. The one exception is closing a ticket already marked Done or Dropped, when the
  person agreed to that.
- **Only this project's tasks move.** On GitHub, an issue a stranger opened is never read, moved or
  closed, whatever its label: say how many there are. Another project's tasks are never touched.
- **A move that has started is finished before anything else.** Until then no task can be filed or
  continued.
- **Use the operations in [`../../reference/tracker.md`](../../reference/tracker.md) for both
  places,** each with the file and the settings of its own place. Setup may create, edit and move
  tickets although a move is unfinished.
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
   Jira, the stage map, the task marker and the priority map: step 5b of [`SKILL.md`](SKILL.md).
   Settle these afresh, even if they were recorded for an earlier tracker. Never match an open stage
   (the first six) to a status in Jira's Done category, nor Done or Dropped to one outside it.
4. **Does it already hold buildhand tasks?** Search the new place, open and closed, for tickets with
   the marker settled above (the label `buildhand` on GitHub). Leave out
   [originals](../../reference/rules.md#tasks-that-have-moved) and strangers' issues. If there are
   any, **say how many there are, with up to five titles, and ask whose they are:**
   - **This project's,** from before: they join the moved ones. Keep the marker.
   - **Another project's, or some of each:** they are kept apart by a different task marker. Ask for
     one, such as `buildhand-<project name>`: a label on GitHub, a label or work type in Jira. Search for
     it, and refuse it if any ticket already carries it. The tickets already there are not touched.

   Never decide this yourself, and go no further without an answer.

## 2. Find out what moves

This only reads. Take the old place's settings from `## Tracker` in `docs/buildhand.md`.

1. **The open tasks.** List them with Search. **Every one of them moves:** if the person wants to
   leave one out, explain that it can be dropped before the move or after it. On GitHub, if the
   lookup of an author **fails**, stop here and say so: a task left out by mistake would be lost.
2. **The finished and dropped ones.** List them too, and count them. **Ask whether they come along.**
   Ask this in every move, whatever was answered before:
   - **Bring them:** each gets a ticket in the new place, already finished or dropped there.
   - **Leave them behind:** they stay where they are, unchanged.
3. **Tickets whose state and stage disagree.** For an open one marked Done or Dropped, offer to finish
   closing it, as in section 3 of [`change-choices.md`](change-choices.md); then it counts as finished
   or dropped. If they decline, it stays behind. For a closed one in an open stage, ask whether the work
   goes on: if so it moves as an open task, and if not it counts as dropped.
4. **Each one's stage and priority,** worked out as in section 3 of
   [`change-choices.md`](change-choices.md). In Jira, always ask when one Jira priority could mean two
   of buildhand's. For a finished or dropped task, do not ask: if the priority cannot be told, leave it
   out.
5. **What each one waits on.** From `## Blocked by` on GitHub; in Jira, from the links of type `Blocks`
   and from `## Blocked by` if there is one. Keep every blocker that is moving too. Of the others, leave out
   those that are finished or dropped, and write down the rest by their full link: they stay where they
   are. On GitHub, the rule under Link in
   [`../../reference/tracker-github.md`](../../reference/tracker-github.md) says whether a closed issue
   still blocks: one that a stranger opened and closed themselves does.
6. **Comments that count and are not yet in the description.** Read every comment that counts, not only
   the latest: on GitHub those of the owner and collaborators, as
   [Comments](../../reference/github-authors.md#comments) says, and in Jira everyone's. Leave out those
   starting with `[buildhand]` and those the description already reflects. If a lookup fails, stop and
   say so.
7. **The branch** of each open task that has one. If `## Change` has a pull request,
   [check whose it is](../../reference/github-authors.md#pull-requests) first. If a lookup fails, stop and
   say so. **If it may not be used, the task has no branch,** whatever `## Change` says. Otherwise, if there
   is a **Branch** line, keep it. If not, take the branch of the pull request from
   `gh api "repos/<owner/name>/pulls/<number>" --jq .head.ref`. With no pull request either, look on this
   computer and in the repository for a branch that starts with the task's key in lower case, without
   `#`, and a hyphen, such as `12-`.
8. **What cannot come along.** Attachments and pictures kept in Jira stay on the original. In Jira, so do
   links other than `Blocks`. A tracker can also limit a description's length: Jira takes at most
   32,767 characters, GitHub 65,536. If a text is too long, ask the person what to leave out, never
   the Brief: the full text stays on the original.

## 3. Say what will move, and get one yes

**First, if the tasks go from Jira to GitHub, find out who can read the repository:**
`gh repo view <owner/name> --json visibility --jq .visibility`. If it says `PUBLIC`, or the lookup
fails, **warn before anything else.** Say that anyone will be able to read these tasks: their titles,
descriptions, priorities, the comments added to them, and the address of the Jira site in the link to
each original. **List the title of every task that would be copied,** finished and dropped ones
included if they come along. Then ask whether to go ahead, and **wait for a clear yes to this
question.** Without one, change nothing anywhere, and offer to keep the tasks where they are. If it
says `INTERNAL`, say that everyone in the organisation will be able to read them.

Then show one list of everything that will change, and **wait for a yes:**

- from where to where;
- every open task, with its key, title and stage, and how many finished and dropped ones come along or
  stay behind;
- that each gets a new key, and keeps its title, description, stage, priority and the tasks it waits on;
- that comments stay on the original, and how many will be added to descriptions first;
- what stays behind, from point 8 above, and any task that waits on a ticket that does not move;
- what will be added in the new place: labels, or a board and its parts;
- this project's tasks that are already there, and how open ones will be shown;
- the pull requests that get a note with the new key;
- that each original of an open task is closed with a link to its new ticket and loses buildhand's
  marker, while those of finished and dropped tasks only get the link. If the originals are on a public
  repository, add that the links show the address of the Jira site to anyone;
- for a board left behind, what happens to it, asked as in section 2 of
  [`change-choices.md`](change-choices.md);
- the settings that change, with any other choices changed in this run;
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
| Finished and dropped tasks | `come` or `stay` |
| Tasks already in the new place | `none`, `another project's`, or `join:` and their keys |
| Public copy agreed | `yes` or `not needed` |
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
  `yes`, or `left open`.
- **New place** is the block of [`starter/buildhand.md`](starter/buildhand.md) for the new tracker and
  display, without its `###` and `####` headings. For a new board, write `not created yet` as its number
  and its link. For any board, add the **Board setup** and **Board view** rows described in step 6 of
  [`github-board.md`](github-board.md).
- **From here on, take the settings of both places from this record,** not from `## Tracker`. Wherever
  another file says to read or write the tracker's settings, use **New place** or **Old place**.

### Step 2. Make the new place ready

- **Labels:** create those that are missing of the eleven in step 5a of [`SKILL.md`](SKILL.md), with
  the marker recorded in **New place**.
- **A board:** do step 6 of [`github-board.md`](github-board.md), reading and writing the settings in
  **New place**. Use **New board title** for a new board. If the number is `not created yet` and this
  step may have been started before, first look for a board with that title among the owner's, and ask
  whether it is the one setup was creating.
- **Jira:** nothing to create. Confirm that every status and priority in the maps is still there.

If the record says `join:`, show every open task already in the new place the way just settled: if its
stage or priority is not written where the new place keeps it, work it out as in section 3 of
[`change-choices.md`](change-choices.md), then give it its label, card, status and priority. Change
nothing else on it. With `another project's`, touch none of the tickets already there.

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
   - `## Stage`: as it is, with its date. If it is missing, or is not the stage in the record, write the
     stage in the record with today's date.
   - `## Priority`: only if the new place is a board, straight after `## Stage`, with the priority from
     the record. Otherwise leave it out.
   - `## Blocked by`: leave it out. Step 4 writes what the task waits on.
   - **Comments** that count and are not yet reflected: add each as one line under
     `## Briefing notes`, in a list headed **Comments from before the move:**, with who wrote it, what it
     says in full or faithfully shortened, and its link. In a public repository, leave out the writer's name.
   - `## Change`: if the task has no branch, as point 7 of section 2 says, take out any **Branch** and
     **Working copy** lines. If it has one, add these two lines, unless they are there already:

     ```markdown
     Branch: `<branch name>`
     Working copy: `<the old key, in the form used for the folder, such as 12>`
     ```

   - Going from GitHub to Jira, write a `#` number that is not in the record, such as a pull request,
     as its full link.
   - `## Moved from`, at the end, with the full link to the original and nothing else. It replaces an
     earlier one. Never copy a `## Moved to` section.
4. **Write `creating`** in the row's **New ticket**, and save.
5. **Create the ticket** in the new place with Create: the same title, this description, the
   marker and the priority, plus the **Required Jira fields**. The link under `## Moved from` has to be
   there from the start. Send it once.
6. **Write the new key in the row at once,** before anything else.
7. **Show its stage** with Move, without rewriting `## Stage`. For a finished or dropped task, this
   closes the new ticket.

If Create is refused, nothing was made: put `-` back. If the reason is one that trying again will not
change, follow [If the move cannot go on](#if-the-move-cannot-go-on).

#### Looking for a ticket made just before a stop

List every ticket in the new place that carries the new marker, open and closed, with its description (on
GitHub, only those of the owner and collaborators). Do not limit the list by date. The one you want has
exactly the original's link under `## Moved from`, is not an original itself, and its key is in no other row and not among **Tasks already in the new place**.

- **One:** write its key in the row, and go on from point 7.
- **None:** wait a minute and look once more, because a new ticket can take a moment to be listed. If
  there is still none, it was not made: carry on from point 2.
- **More than one:** write down the oldest. Step 5 deals with the others.

### Step 4. Set the links

Only now does every task have a new key. For each row:

1. **What it waits on.** For each old key in **Waits on**, use Link with the two new keys. For a key
   left behind whose row says Done or Dropped, do nothing. For any other key left behind, or a full link, add
   `- <full link>` under `## Blocked by`. Only between two projects on the same Jira site, and never with
   `leave behind`, link the new ticket to that ticket instead; if Jira refuses, add the full link after all.
   Skip what is already there.
2. **Keys in the text.** In the description, replace the key or the link of every original in the record
   with the new ticket's. Match whole keys only: `SHOP-1` is not part of `SHOP-12`. Leave the key of a row
   left behind, `## Moved from`, branch names, working copies, and links to pull requests and comments as they are. If the two Jira
   projects have the same key, on two sites, write the new tickets' full links, and change no key that
   is inside a link.

### Step 5. Check every new ticket

Read each new ticket again, and its original with all its comments that count. (With `leave behind`, compare
with the record alone.) Compare:

- the title, and every section of the description apart from the changes in steps 3 and 4. The
  formatting may differ between trackers; the words may not;
- the comments. Add any that is not reflected in the new ticket yet, such as one written since it was made,
  as in step 3;
- the stage, in `## Stage` and as the new place shows it, and the priority;
- everything it waits on, in either form step 4 allows: a link between the tickets, or the full link under
  `## Blocked by`. Then the link under `## Moved from`;
- the marker, and that the ticket is open or closed as its stage says.

Put right what is not. Then check the whole:

- **No row is without a new key,** except one marked `left behind`. Do steps 3 and 4 for any that is.
- **No two tickets in the new place come from the same original.** List them as in
  [Looking for a ticket](#looking-for-a-ticket-made-just-before-a-stop). If there is a second one for a row,
  keep the one in the record. Tell the person, close the other as dropped, then take the marker off it. If the
  row says `left behind`, write the ticket's key there instead, and do step 4 and this check for it.
- **No open task is missing from the record.** (Not with `leave behind`.) Search the old place again. If one
  appeared since, show it, with the warning in section 3 if it applies, and ask for a yes. On a yes, add a row
  for it and do steps 3 to 5 for it. On a no, add a row that says `left behind`, and name it at the end.

**Never go on while a task has no new ticket, or has one that does not match.** If one cannot be made
right, stop, say which and why, and leave the record in place.

### Step 6. Change the settings

In one save, replace everything under `## Tracker` in `docs/buildhand.md`, up to the next `##` heading,
with what is under **New place**, adding the starter's `###` and `####` headings back, and write 7 as the
next step. Keep the record. From now on the new tickets are the tasks.

### Step 7. Note the pull requests

For each open task with a pull request in `## Change`,
[check whose it is](../../reference/github-authors.md#pull-requests). If it may not be used, leave it
alone: continue refuses it later. Otherwise list its [comments](../../reference/github-authors.md#comments),
and unless a trusted one says so already, post this, with the new key and no link:

```
gh pr comment <number> --repo <owner/name> --body "[buildhand] This change now belongs to task <new key>."
```

Change nothing else on the pull request, its branch or its title.

### Step 8. Close the originals

**The old board first,** while its issues still carry the marker. If the record says `remove`, follow
[Taking cards off a board](change-choices.md#taking-cards-off-a-board), with the marker in **Old place**.
If that board cannot be reached or changed, leave its cards and say so.

Then take the rows one at a time. **Only a row with a new key:** never close an original without one. Skip a
row whose **Original closed** is not `-`. Find the original by its key, which also works after its marker is
gone. On GitHub, if it is no longer a trusted person's issue, leave it, write `left open` and say so.

1. **Read it and its comments that count once more.** Bring over to the new ticket whatever a person added or
   changed since step 5, as in step 3. If a lookup fails, stop and say so.
2. Add `## Moved to` at the end of its description, with the full link to the new ticket. Change nothing
   else in the text.
3. **For a finished or dropped task, go to point 6:** it is already closed, and only gets the link.
4. **Close it.** On GitHub, take off the stage and priority labels it carries, then
   `gh issue close <number> --reason "not planned"`. In Jira, move it to the status the old stage map
   gives for Dropped, without adding a label.
5. **Take the marker off, last.** On GitHub, and in Jira when it is a label, remove that label and no
   other. When it is a Jira work type, change the ticket to the project's ordinary task work type.
6. Read it back, and write `yes` under **Original closed**.

If one cannot be changed or closed, follow [If the move cannot go on](#if-the-move-cannot-go-on).

### Step 9. Clear the record

Check that `## Tracker` describes only the new place and, unless **Old tasks** says `leave behind`, that no
row with a new key has `-` under **Original closed**.

Tell the person how many tasks moved, each open task's old and new key, the link to the new tracker, and
what stayed behind. **List the originals that are still open,** by key and with their new tickets if they
have one, so that the person can close them. Say that `/buildhand:continue <new key>` carries on with a task.

Then, last of all, remove the whole `## Unfinished switch` section, and go back to setup, whose
[Finish](SKILL.md#3-finish) says what to do with the changed settings.

## 5. Finish a move that stopped

The person already said yes to this move. Say from where to where, how many tasks have their new ticket,
and what is left. Ask none of the choices again. Read the record. **Old tasks** says what to do:

- **`call off`:** go to [Calling the move off](#calling-the-move-off), and do nothing else here.
- **`leave behind`:** check that the new place can be used, as in point 1 of section 1. Then go to point 3.
- **`move`:** check that both places can be used, as in points 1 and 2 of section 1. Then go to point 1.

If the old place is needed and cannot be reached, follow [When the old tracker cannot be
reached](#when-the-old-tracker-cannot-be-reached). For anything else that is missing, say what, and offer
to try again or to follow [If the move cannot go on](#if-the-move-cannot-go-on).

1. If the tasks go to GitHub and **Next step** is 5 or lower, look up again who can read the repository. If
   it says `PUBLIC` or the lookup fails, and **Public copy agreed** is not `yes`, give the warning in section 3
   and wait for a clear yes before making another ticket.
2. Once they said yes to it, write `yes` in that row.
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

- **If Next step is 6 or lower,** offer to call the move off. Nothing in the old place has changed.
- **If it is higher,** the new tickets are the tasks, and the move cannot be called off. For originals that
  cannot be changed or closed, offer to finish without them. On a yes, write `left open` under **Original
  closed** in their rows, and carry on with the rest.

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
2. For each row with a new key that does not say `called off` yet: close the new ticket as dropped, then take
   the marker off it, skipping what is already done. Then add `, called off` after the key. If the new
   place refuses to close it, add `, called off, still open` instead.
3. Look once more, in the same way, for a ticket with the link of any original in the record. Close any you
   find like the others.
4. Leave alone the labels, the board and the tasks that were already there. Name the tickets that are still
   open, so that the person can close them. Last of all, remove the whole `## Unfinished switch` section.

The old tasks carry on as before, and the person can choose another place.
