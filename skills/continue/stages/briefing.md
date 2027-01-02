# Briefing

Turn a captured bug or idea into a Brief the person approves. Everything lands on the ticket.
Nothing in the repository changes in this stage.

| | |
|---|---|
| **Reads** | the ticket · for a part, its parent's Brief and **Settled** · the project description · `docs/wordbook.md` · `docs/decisions/` · the other open tasks · the code the task touches (through a helper) |
| **Writes** | `## Briefing notes` and `## Brief` on the ticket · `## Project description`, once the person confirms it · links the person agreed to · new tasks when a task is split · `## Parts` on a task kept as their parent |
| **Ends at** | the Brief gate, or the end of a split |

## 1. Enter

If the stage is Captured, move the task to **Briefing**. Read `## Briefing notes`, if there are any.

**If an agreed split is recorded under Settled, finish it first.** Do not ask about it again. Follow
steps 3 to 6 of [section 4](#4-split-it-if-it-is-too-big), adding only the parts and links that are
missing.

**If the task changes the settings of an outside tool,** such as a tracker or a chat app, **or its `## Change`
lists outside changes,** follow [In Briefing](../outside-changes.md#in-briefing) throughout this stage, before
asking or resuming anything, whatever the task changes now. Do the same as soon as it turns out that it does.

**If the task is a part, read `## Brief` and Settled on its parent before asking anything.** Do not ask again about
what is settled there. If the part conflicts with it, say so and ask which is right: the plan for the whole changes
only with the person's yes, as [parents.md](../parents.md#the-plan-for-the-whole) says.

**If the task is a bug, or describes something broken, and Settled has neither its cause nor a best guess
the person chose, go to section 2 before asking anything.** Do the same if **Still open** says that the
cause proved wrong. Otherwise resume from **Still open**.

## Before the first question: the project description

**Do this before the first question about the task,** whichever section or file that question comes from, and
each time Briefing starts or resumes. Only two things come before it: finishing an agreed split, and looking for
a bug's cause. If the cause cannot be found, do this before offering the three choices in section 2.

Find the description [that counts](../../../reference/project-description.md#which-one-counts). Then:

1. **If a part is missing,** ask for it as [Asking for
   it](../../../reference/project-description.md#asking-for-it) says. If the person skips it or a part of it,
   note `Project description: skipped in this task` under **Settled** and carry on. **Write that note only once the
   other parts are saved, or all of it is skipped.** With that note there, do not ask again in this task. The next
   task's Briefing does.
2. **See whether the task goes against a settled part.** It does only if it is something the project is
   deliberately not, or is for other people or another purpose than the description names. An example is online
   payments in a project that is "not a shop".

   **A task that only changes how people get it or use it, or adds to what is said, fits:** ask nothing here. An
   example is a program to install where people now open a web page. [The Brief](#5-write-the-brief) gives the new
   wording.
3. **If it goes against one,** say so, and let the person choose. Recommend one, with a reason:
   - **Change the task:** settle with them how it fits.
   - **Change the description:** settle what it will say. The new wording goes into this task's Brief, because it
     is not true before the task is finished. Only if the description is wrong already, whatever becomes of the
     task, follow [Changing it](../../../reference/project-description.md#changing-it) now.
   - **Drop the task:** follow [Dropping a task](../SKILL.md#dropping-a-task).

   Note the answer under **Settled**, with any new wording. **With that note there, do not raise the same point
   again,** even though the description still reads as before. Look once more if an answer in section 3 changes
   what the task is.

## 2. Look before asking

Start a read-only helper agent to find out how the relevant part of the project works today:
where the behaviour lives, what tests cover it, and which recorded decisions apply. Give it the
project description, if there is one. Ask it for conclusions, not file contents, and tell it to read no
issues, comments or pull requests on GitHub. This keeps you from asking the person anything the project can already answer.

**If the task is a bug, or describes something broken, make it happen first.** Do this for an idea too,
without asking whether it is a bug: never raise a task's kind yourself. Run the relevant test or
start the project (the run command is in `docs/buildhand.md`) and trigger the problem. This is your
work, not the read-only helper's. Always do it in a throwaway working copy that you remove afterwards,
never in the person's own checkout. Find the confirmed cause, and stop there: the fix belongs to
Building. Note the cause and how to make it happen under **Settled**. Skip this if **Settled** already has the cause, or a best
guess the person chose, unless it is marked as wrong.

**If Still open says that the cause proved wrong,** confirmed or not, mark it as wrong under **Settled**
and start from what the builder found. If that confirms the real cause, note it under **Settled** and
rewrite the Brief. Otherwise look for it again from there, and if you still cannot confirm it, offer the
three choices below. Then take the point out of **Still open**.

**If you cannot make it happen, or cannot confirm its cause,** first note what you tried under
**Settled**, and the choice below under **Still open**. Settle [the project
description](#before-the-first-question-the-project-description) next, if that is still to be done. Then say what
you tried, and let the person choose.
Recommend one, with a reason:

- **Wait for more detail:** say what would help. Add it to the choice under **Still open**, post a
  `[buildhand]` comment, and stop, leaving the task in Briefing.
- **Drop it:** follow [Dropping a task](../SKILL.md#dropping-a-task).
- **Go ahead on a best guess:** note under **Settled** your best guess, and that the person chose to go
  ahead with the cause unconfirmed. Then carry on.

**If the choice is already under Still open when you resume,** do not repeat what was tried: ask for the
choice again. Try again only if there is new detail, starting from it. Take the choice out of
**Still open** once the cause is found or the person has chosen to go ahead.

Never choose for them, and never present a guess as the cause.

**Look for dependencies.** List the open tasks with Search, and Read any whose title suggests that this
task cannot be built until it is finished. If one is, and there is no link yet, suggest the link as one
of the questions in section 3, with the reason. Add it only on a yes, as "Dependencies" in
[rules.md](../../../reference/rules.md#dependencies) says. Note the answer under **Settled**, and do not
suggest a link again that the person turned down or had removed. Do the same if an answer in section 3
brings up a dependency.

## 3. Ask until nothing is open

First settle [the project description](#before-the-first-question-the-project-description), if that is still to be
done.

Ask the person one question at a time. Each question comes with the answer you would
recommend and a one-line reason, so they can simply agree.

Ask about the product, never about the engineering:

- **Who and when.** Who needs this, and at what moment in their work?
- **What should happen.** Walk through it step by step from that person's side, including
  what happens when something goes wrong or is empty.
- **Edges.** The unusual cases that would embarrass you if they were missed.
- **Left out.** What this task will deliberately not do.
- **Words.** If the task uses a word the wordbook lacks, or uses one differently, settle
  the meaning now.
- **Earlier decisions.** If the task conflicts with a recorded decision, say so plainly and
  ask whether the task changes or the decision is replaced.
- **Proof.** What would they try, by hand, to be satisfied it works?

Update `## Briefing notes` as each answer lands, not at the end:

```markdown
## Briefing notes

**Settled:**
- ...

**Still open:**
- ...
```

Stop asking when **Still open** is empty. Do not ask questions whose answer would not
change what is built.

## 4. Split it if it is too big

One task should be one change that can be tried and accepted on its own. If it is not,
split it into **parts**: each part delivers something a person can try by itself. Prefer
several small parts to a few large ones.

**If `## Change` lists outside changes,** first [compare them with the
plan](../outside-changes.md#changes-made-before-this-briefing).

1. Show the parts (a title and one line each, and which must come first). Next to them, show:
   - **what happens to the task itself.** Always offer both choices, and recommend one with a reason that comes
     from these parts:
     - **Keep it as the parent of its parts:** it stays open, holds the plan for the whole, and closes by
       itself when no part is open. Recommend this when the parts serve one goal and only the whole shows that
       it works. In Jira, first check what
       [Parents as Epics](../../../reference/tracker-jira.md#parents-as-epics) asks for, only by reading. Say
       that the ticket will become an Epic if Jira allows the change and keeps its details, or that it stays an
       ordinary ticket, and why. If it is a bug marked with the work type `Bug`, say that an Epic loses that
       type, and that the ticket still says it is a bug.
     - **Drop it:** only the parts remain. Recommend this when each part is useful whether or not the others
       are built.

     **If the task is itself a part, do not offer this:** there is no parent inside a parent. Say that its
     smaller parts take its place under the same parent;
   - for each task waiting for it (find them with Search), which parts it will wait for now, or, if
     it is kept, whether that task will wait for the whole parent instead. Recommend one. If you cannot
     tell, suggest the whole parent, or all the parts if it is dropped;
   - if it waits for anything itself, which parts will wait for it. If that is not a buildhand task,
     you cannot add the link: ask the person to add it on the tracker once the parts exist.

   Get one yes that covers the parts, the choice and these links. If the person changes the choice, show the
   links that go with it first.
2. Before creating anything, write the agreed split under **Settled** on the split task: whether it is kept or
   dropped, its parent if it is a part, each part's title and line, and every link to add or remove. If it
   has a cause or a chosen best guess under **Settled**, say which parts it applies to.
3. **If the split task is kept, have the Brief for the whole approved.** Skip this if **Settled** says that it
   is. Write `## Brief` as "The Brief for a parent" in
   [brief-layout.md](../../../reference/brief-layout.md#the-brief-for-a-parent) says, show it, and ask for
   **Approve**, **Change something** or **Stop for now**, as in [section 6](#6-the-brief-gate). Leave out
   the sentence about notes for the build: this Brief has none. If a change touches the parts or the links,
   correct the record too. Create no part before the approval. On **Approve**:
   - in one edit, note the approval and its date under **Settled**, and add `## Parts` with the single line
     `Not all parts are made yet.`;
   - move the split task to **Building**, and use Mark parent. If it cannot be shown as a parent, say why.
4. Create each part with the tracker's Create operation, at the same priority, with a body
   that names the split task, and the split task's kind under `## Kind`. For a bug, the body has the
   same three parts as a [captured bug](../../capture/SKILL.md#steps).
   Copy every settled point to **Settled** in the `## Briefing notes` of each part it applies to, as part of
   creating it. For a bug, that includes the cause, or the chosen best guess marked as unconfirmed, and how to make
   the problem happen. **Leave out what is only about the ticket itself,** such as the record of a split, a link,
   a change to an Epic or a skipped project description.
   Add its key to the record as soon as it is created. A part that
   already has a key or a link there exists: never make it again.

   **After a stop, before creating a part that has no key in the record, search all tasks for it,** open and
   closed: it may have been created just before. It has the part's title and names the split task or, if it gets
   a parent, has that parent under `## Part of`. If you find it, write down its key and add only what is missing
   below.

   **If the part gets a parent,** the split task or the one that task was a part of, its description has
   `## Part of` with the parent's key from the start. Once the part is made, add its line to the parent's
   `## Parts`, then use Set parent.
5. Link parts that depend on each other with the Link operation, and add the other links that were
   agreed. Once a waiting task has its new links, remove its link to the split task, with the split as the
   reason. A task that waits for the whole parent keeps its link. If the split task is kept, also remove its own
   links to what it waited for, once the parts have them.
6. **If the split task is dropped:** only when all the links are in place, comment on it listing the parts, then
   move it to **Dropped** with the reason "split into parts".

   **If the split task was a part,** do the same, but before the move to Dropped, add the smaller parts to the
   list in the parent's Brief, then
   [take the split task out of its parent](../parents.md#taking-a-part-out-of-its-parent). The smaller parts
   have its place now, so this does not close the parent.

   **If the split task is kept:** only when all the links are in place, take the line
   `Not all parts are made yet.` out of `## Parts`, and comment on it listing the parts. It stays in
   Building. Then look whether it can [close](../parents.md#closing-a-parent) already: this matters only if
   the split was finished late.

Then stop, unless [parents.md](../parents.md) or [Start](../SKILL.md#start) sent you here to finish the split: then
go back there. Each part is continued on its own with `/buildhand:continue`.

## 5. Write the Brief

Read [`../../../reference/brief-layout.md`](../../../reference/brief-layout.md) and write
`## Brief` onto the ticket from what was settled. For a bug, it explains the cause in the part
the person approves, and says so if the cause is unconfirmed. If it is,
"Left out on purpose" says that the problem may still happen. This step is never skipped, even when
the person wants to start building straight away.

**If the finished task would make a settled part of the project description untrue or incomplete, or Settled says
that the description changes with this task,** the Brief gives the new wording under
`### Project description`, and the builder's notes the old. It changes together with the task, so leave
`## Project description` alone.

## 6. The Brief gate

**If `## Change` lists outside changes,** first [compare them with the
Brief](../outside-changes.md#changes-made-before-this-briefing).

Show the person the product layer of the Brief (not the builder's notes) and ask for their
decision:

- **Approve** - it describes the right thing.
- **Change something** - they say what; update the notes and the Brief, and ask again.
- **Stop for now** - leave it in Briefing.

Mention in one sentence that you have also written notes for the build and what approach
you chose, in plain words. Do not ask them to approve those.

On **Approve**:

1. Move the task to **Ready to build**.
2. Read the task again for what it waits for. If it is blocked, name each task it waits for and stop.
3. Ask one thing: build now, or later? On "now", read [building.md](building.md) and carry
   on. On "later", post a `[buildhand]` comment that the Brief is approved, and end.

Never start building without an approved Brief.
