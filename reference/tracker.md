# The tracker seam

buildhand's skills never call an issue tracker directly. They use the twelve operations
below. Each supported tracker has one file that says how to carry them out.

| Tracker named in `docs/buildhand.md` | File to read |
|---|---|
| `github` | [tracker-github.md](tracker-github.md) |
| `jira` | [tracker-jira.md](tracker-jira.md) |

Read that file before the first operation. If the repository names a tracker with no file
here, stop and say that buildhand does not support it yet.

## The twelve operations

| Operation | Given | Returns |
|---|---|---|
| **Create** | title, description, priority, kind | the new task's key and link |
| **Read** | a task key | title, description, status, priority, kind, marker, what it waits for, its parent or its parts, recent comments from people whose words count |
| **Edit description** | a task key, the full new description | nothing |
| **Move** | a task key, a stage | nothing; the ticket shows the status mapped to that stage |
| **Set kind** | a task key, `Bug` or `Idea` | nothing; the ticket carries the mark of a bug, or no longer does |
| **Comment** | a task key, one line of text | nothing |
| **Link** | two task keys, "A blocks B" | nothing |
| **Unlink** | two task keys, "A no longer blocks B" | nothing |
| **Mark blocked** | a task key | whether the blocked mark was changed; an open task that is blocked now carries it, and any other does not |
| **Mark parent** | a task key | nothing; the ticket is shown as a parent, or the reason why it cannot be |
| **Set parent** | a part's key, and its parent's key or none | nothing; the part is shown under that parent, or no longer is |
| **Search** | a filter: open tasks, by stage, by priority, by kind, waiting for a given task, parts of a given parent, with a project description | a list of tasks, each with its stage, its priority, its kind, its parent or its parts, and the unfinished tasks it waits for |

Every operation applies only to tickets that carry the task marker. **Create** adds the
marker; **Search** filters on it; the others refuse a ticket without it, with one
exception in [Jira's file](tracker-jira.md#the-marker). None applies to an original,
the ticket a moved task had before, as "Tasks that have moved" in [rules.md](rules.md) says:
**Search** leaves out every ticket with a section `## Moved to`. Only setup, finishing a move, works on one.

On GitHub they also apply only to issues opened by the owner or a collaborator, as "Whose words
count" in [rules.md](rules.md) says. **Read** finds out who wrote the ticket and each comment before
reading them, **Search** leaves out strangers' issues, and the others refuse them.

**The kind is always read from `## Kind` in the description,** by Read and by Search, and never from
the mark. **Set kind** changes only the mark, once `## Kind` has been rewritten. If a bug cannot be
marked, follow "Bugs and ideas" in [rules.md](rules.md#bugs-and-ideas).

**Parents and parts are always read from `## Parts` and `## Part of`,** by Read and by Search, and never from
what the tracker shows. **Mark parent** and **Set parent** change only the display, once those sections have
been written. To find the parts of a parent, take the tickets listed under its `## Parts`, and the open tasks
that name it under `## Part of`. Read looks up each one's title and stage. "Parents and parts" in
[rules.md](rules.md#parents-and-parts) says what to do when they differ.

**Unlink** needs the marker, and on GitHub a trusted author, only on B, the task that was waiting. A is
not changed, so it can be any ticket. Before **Link**, **Unlink** or dropping a task, follow
"Dependencies" in [rules.md](rules.md). "The blocked mark" [there](rules.md#the-blocked-mark) says when
to use **Mark blocked**: after **Link** and **Unlink**, around a **Move** to Done or Dropped, and after
every **Search** or **Read**.

**Before Create, and before a task changes stage, read `docs/buildhand.md` again.** If it has a
section `## Unfinished switch` or a row Board setup, stop without changing anything and tell the
person to finish the change by running `/buildhand:setup` again. Another session may have started
it since this one began. For a change of stage, do this before `## Stage` is rewritten, as
"Moving a task to a new stage" in [rules.md](rules.md) says, and not between that and Move. Do the same
before a task's kind is changed. Setup itself is not held up by this.

## The link to the tracker

Each tracker's file also says how to form the link a person opens to see the whole
tracker: every ticket in the repository or project, not only those with the task marker.
Setup shows this link. If the tracker's tasks are also displayed on a separate board, the
file says how to form the link to that too, and setup shows both. Neither is one of the
twelve operations, and neither is the **Link** operation, which joins two tasks.

## Adding a tracker

Write one file, `tracker-<name>.md`, that explains each of the twelve operations for that tracker, including
how it shows a stage, how it stores the marker, how it marks a bug, how it records "blocks", how it shows the
blocked mark, and how it shows a parent and its parts. Say how an original is closed when tasks move away, in
step 8 of
[move-tasks.md](../skills/setup/move-tasks.md). Say how it finds out who wrote a
ticket or a comment, or that it does not check. Also explain how to form the link to the whole
tracker. Add a row to the table above. No other skill needs to change.
