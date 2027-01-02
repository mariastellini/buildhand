# Working with a parent and its parts

What to do with a parent, and when one of its parts is added, made a separate task, finished or dropped.
"Parents and parts" in [rules.md](../../reference/rules.md#parents-and-parts) says what they are, and holds
throughout. A parent is made only by [a split](stages/briefing.md#4-split-it-if-it-is-too-big).

Before anything else here, finish [what a stop left half done](#what-a-stop-left-half-done). "Closing" below
always means [Closing a parent](#closing-a-parent).

## What a stop left half done

Finish it without asking again:

- **A parent's split:** `## Parts` says `Not all parts are made yet.`. Move the parent to Building and use Mark
  parent, if that is still to be done, then follow steps 4 to 6 of
  [the split](stages/briefing.md#4-split-it-if-it-is-too-big), adding only what is missing.
- **Any other split:** a task in Briefing has an agreed split under **Settled**, and a part of it exists already.
  Finish it as [Briefing](stages/briefing.md#1-enter) says.
- **A parent's drop:** **Settled** on an open parent says that it is being dropped. Carry on from step 5 of
  [Dropping a parent](#dropping-a-parent), with the answers noted there.

**It also covers other tasks:** the parts that exist, and every waiting task that the drop says to drop. Until it
is finished, never list or continue one of them: its links or its stage may still be wrong.

## Continuing a parent

Never follow a stage's file for a parent: it has nothing to build, check or accept.

1. Finish [what a stop left half done](#what-a-stop-left-half-done). After a drop, stop. After a split, carry on
   with point 2.
2. **Look up every part,** as "Parents and parts" in
   [rules.md](../../reference/rules.md#parents-and-parts) says, and correct the list if it does not match.
3. If no part is open, follow Closing, and stop.
4. **Show the plan:** the Brief for the whole, shortened, then every part with its key, title and stage, which
   of them are blocked and by what, and how many are finished.
5. **Ask which part to take.** Recommend the first ready one in priority order. Then continue that part from
   [Start](SKILL.md#start) with its key. If every open part is blocked, say so: one can still be taken for
   its Briefing.

## Adding a part

Only to an open parent, and only as a new task. If the person names a task that exists already, say that it
cannot become a part, and leave it as it is. If the task it should belong to is not a parent, say so, and offer
to file a task of its own instead.

1. Draft the part with steps 1 to 4 of [capture](../capture/SKILL.md#steps). Propose the parent's priority.
   If something should wait for the part, or the part for something, check for
   [loops](../../reference/rules.md#loops), through the parent too.
2. Show the draft, the parent's name, any links, and the line that will be added to the list of parts in the
   Brief for the whole. [Compare it with the plan for the whole](#the-plan-for-the-whole) too.
   **Change nothing before a yes to all of it.**
3. Create the part with the tracker's Create operation, as in step 6 of capture, with `## Part of` and the
   parent's key in its description from the start.
4. Add its line to `## Parts` and to the list in the Brief, then use Set parent.
5. Add the links, and post a `[buildhand]` comment on the parent.

## Making a part a separate task

1. Say what will change: the part carries on by itself, with its stage, priority and links, and leaves the
   parent's list. If tasks wait for the parent, name them and say that they will no longer wait for this one, or, if
   another open part waits for it, that they still do, through that part.
   [Compare it with the plan for the whole](#the-plan-for-the-whole) too.
   **If no other part is open, say that this also closes the parent, and whether as Done or as Dropped.** If
   as Done, name the waiting tasks that this frees. If as Dropped, settle the tasks that wait for the parent, as in
   [Dropping a task](SKILL.md#dropping-a-task). **Change nothing before a yes.**
2. [Take it out of the parent](#taking-a-part-out-of-its-parent).
3. Post a `[buildhand]` comment on both, and follow Closing.

### Taking a part out of its parent

**If the part has no Brief of its own and is not being dropped or split,** first copy the parent's settled points
into it, as step 4 of [the split](stages/briefing.md#4-split-it-if-it-is-too-big) says.

In this order, so that a stop leaves nothing unclear: take `## Part of` off the part, use Set parent with no
parent, and take the part's line out of `## Parts` and out of the list in the Brief for the whole.

### The plan for the whole

When a part is added or made a separate task, or its Briefing changes the plan, compare that with the goal,
"Left out on purpose" and the checks in the Brief for the whole. **If something there no longer fits, propose the
new wording under the same yes,** and write it together with the change to the list of parts.

**Do the same with every line under Settled that no longer fits,** on the parent, in that same edit, and on its open
parts. Never change the record of the agreed split, or any other line that these instructions look for there.

## Dropping a parent

1. Find the unfinished parts. **Ask about each one:**
   - **Drop it too.**
   - **Keep it** as a task of its own.
2. Find the tasks waiting for the parent, and for each part that will be dropped. Ask about each as in
   [Dropping a task](SKILL.md#dropping-a-task), which also covers one that is the last open part of another
   parent. A part that is dropped too needs no answer there.
3. Confirm everything once. Until every question has an answer and the drop is confirmed, change nothing.
4. Note under **Settled** on the parent that it is being dropped, with the reason and every answer. From here
   until step 8, never follow Closing for this parent.
5. If the `## Change` of a task that will be dropped lists an outside change that is or may be live, settle each
   one first, as [Undoing a change](outside-changes.md#undoing-a-change) says. Only then change the links that were
   agreed, adding new ones before removing old ones.
6. [Take each part that is kept out of the parent](#taking-a-part-out-of-its-parent), and post a
   `[buildhand]` comment on it.
7. Move every other unfinished part, and every waiting task that is dropped too, to Dropped. Start with the ones
   that wait for the others, and add a `[buildhand]` comment with the reason to each. Ask about an open pull
   request as for any dropped task.
8. Move the parent to Dropped, and add a `[buildhand]` comment with the reason.
9. For each dropped task that was a part of another parent, follow Closing for that parent.

## Closing a parent

Do this whenever a part was accepted, dropped or taken out, and whenever a parent turns up with no open part.
Nobody accepts the whole: the parent closes by itself.

1. Look up every part again. **Stop here, and leave the parent open,** if one is open, if a lookup fails, if
   a line leads to a ticket that is not a task and the person has not yet said to take it out, if `## Parts`
   says `Not all parts are made yet.`, or if the parent is being dropped.
2. Work out how it closes: **Done** if at least one part is Done. **Dropped** if every part was dropped, or
   none is left. If it is Dropped and tasks still wait for it, settle those with the person first, as
   in [Dropping a task](SKILL.md#dropping-a-task).
3. Write `## Closing note` on the parent: each part and whether it was finished or dropped, with the dropped
   ones named, and, if it closes as Done, the checks for the whole, copied from its Brief. **Copy every check, and
   mark each one that cannot be tried,** naming the task it needs: a part that was dropped, or one that was made a
   separate task and is not Done.
4. Move the parent to that stage, and post a `[buildhand]` comment.
5. On each task that was waiting for the parent, update the [blocked mark](../../reference/rules.md#the-blocked-mark),
   and post a `[buildhand]` comment that the parent is closed, and either that the task is no longer blocked or
   what it still waits for.
6. Tell the person that the parent is closed, and which parts were dropped. **Only if it closed as Done,** also
   give the checks as they are in the closing note, marks included, so that they can try them. Say that this is only
   a reminder: nothing waits for them. If a check that can be tried fails, offer to capture it as a new task,
   because a closed parent is not reopened. **Never offer that for a marked one.**
