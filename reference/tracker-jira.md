# Jira

How to carry out the twelve tracker operations in Jira, through the Atlassian connector.

## Before the first call

- **The connector.** The operations use the Atlassian connector's Jira tools. If none is
  available in this session, stop and tell the person to connect it (setup explains how).
- **The site.** Every call needs the site's `cloudId`. Take it from `docs/buildhand.md`. If
  it is not recorded there, call `getAccessibleAtlassianResources` once and use the site the
  settings name.
- **The settings.** From `docs/buildhand.md` you need: the project key, the task marker
  (a label, or a work type), how bugs are marked, the blocked flag, the stage map and the priority map.

## The marker

`docs/buildhand.md` records one of two markers.

| Marker | On create | In a search | To check a ticket |
|---|---|---|---|
| A label (default `buildhand`) | add it to `labels` | `labels = "<label>"` | the label is present |
| A work type | create with that work type | `issuetype = "<name>"` | the work type matches |

Refuse to edit, move, comment on or link a ticket that does not carry the marker. Say which
ticket and why. If a task should wait for such a ticket, the person can add the link in Jira
themselves, and buildhand then respects it.

**The one exception** is a ticket with `## Parts` whose own **Settled** says `Changing to an Epic`: it may have lost
the marker in that change. Only Mark parent may edit or move it, to finish.

## The mark of a bug

`## Kind` on the ticket says whether a task is a bug. The setting **Bugs marked with** says how Jira
shows it. Setup works out which way the project can use:

| Setting | A bug | An idea |
|---|---|---|
| work type `Bug` | has Jira's work type Bug | has any other work type, normally the project's ordinary task one |
| label `bug` | has the label `bug` | does not have it |

Use only the way in the settings.

**A parent that is an Epic stays one,** whether it is a bug or an idea. With the work type `Bug` in the
settings it then has no mark, which is not a mistake to correct or a missing mark: `## Kind` still says that
it is a bug.

**When the marker is a work type, never change a ticket's work type
to mark a bug:** buildhand would no longer find the ticket.

## Parents as Epics

A parent is shown as an Epic with its parts inside it, if Jira allows that. Otherwise it is an **ordinary
parent:** it keeps its work type, and only `## Parts` and `## Part of` show what belongs together. Nothing
else differs. Never make a new Epic in its place. `## Parts` makes a ticket a parent, never the work type:
someone's own Epic is not one.

The split task can become an Epic only if all of these are true. Look them up first, only by reading:

- the task marker is a label. If it is a work type, buildhand finds its tasks by that type, and an Epic cannot
  have another;
- the project has the work type Epic, and Jira offers it for this ticket (`getJiraIssue` with
  `includeEditableFields`, for the field `issuetype`);
- the ticket is not inside an Epic already: Jira has no Epic in an Epic, and that one is not buildhand's to
  change;
- an Epic can have a priority and the statuses the stage map gives for Building, Done and Dropped. Both can differ
  from a task's. Find these with `discover`: `listJiraProjectIssueTypesMetadata` gives the id of the work type
  Epic, `getJiraIssueTypeMetaWithFields` its fields (with `requiredFieldsOnly: false`), and `listJiraStatuses` its
  statuses.

## Who wrote a ticket

This is not checked in Jira. A Jira project is normally limited to people who were given access, so
buildhand acts on what anyone writes in its tickets. The tasks' pull requests are on GitHub, where
strangers can write: check those as [github-authors.md](github-authors.md) says.

## The link to the tracker

`https://<site>/browse/<KEY>`, with the site's address (such as `acme.atlassian.net`) and
the project key. Take both from `docs/buildhand.md`. During a first setup, before that file
exists, take the site's address from `getAccessibleAtlassianResources` and the key from
the project the person chose. Add no filter to the link: it opens the whole project.

## Changing the marker or a map

The person changes these by running `/buildhand:setup` again, which updates every open
task that carries the marker. While it does, a ticket can briefly hold a `## Priority` section;
setup removes it at the end.
The ticket's Jira priority is otherwise the only place its priority is kept.

## The operations

**Create.** `createJiraIssue` with the project key, the title as summary, the description,
the Jira priority from the priority map, and the marker. When the marker is a label, use
the project's ordinary task work type. For a bug, add [its mark](#the-mark-of-a-bug): the work type
`Bug` instead of the ordinary one, or the label `bug`. If the settings do not say how bugs are marked,
or Jira refuses the ticket because of its work type `Bug`, create it without the mark and say so.
Return the key and the browse link.

**Read.** `getJiraIssue` for the key, asking for description, status, priority, labels, work type and links
(the `evidence` view has the links), and for the flag field named in the settings. Work out what it waits
for, as below. If the ticket has comments, fetch the latest few: they say where the last session stopped.

**Edit description.** `editJiraIssue` with the full description. Read the ticket straight before, and
send the whole text back with one section changed, in the format `appliedContentFormat` says it came in.
For `html`, write the section as HTML too, and pass `contentFormat: html`: sent as Markdown, images,
mentions and panels would be lost.

**Move.** Look up the status the stage map gives for the stage. If the ticket is already in
that status, do nothing. Otherwise `transitionJiraIssue` to it. A transition's own name can
differ from the status it leads to (a transition called "Start" may lead to "In
Progress"), so list the ticket's transitions and choose the one whose **target status**
matches.

If none leads there directly, go through the statuses in between, by the route already found if there is
one. List the transitions again after each one. If a status leads nowhere new, go back to an earlier status
that still has a change not tried, and try that one. Except to go back, never enter the same status twice,
and enter a status in Jira's Done category only if the stage is Done or Dropped. If a transition asks for a
field, such as a resolution, ask the person what to put in it. If there is no way through, or Jira refuses,
take the ticket back to the status it had, if it can be, and stop. Say which status it is in and which
change is missing. Never settle for a different status.

**Set kind.** `editJiraIssue`, as [The mark of a bug](#the-mark-of-a-bug) says. Change only what is not
already right:

- **A parent that is an Epic:** never change its work type. With the label `bug` in the settings, add or take
  off that label.
- **Marked with the work type `Bug`:** give a bug that type. If an idea has it, give it the project's
  ordinary task work type. Take off the label `bug` if the ticket has it.
- **Marked with the label `bug`:** add or take off that label. When the marker is a label too, a ticket
  with the work type Bug gets the ordinary one, whether it is a bug or an idea.
- **The settings do not say how:** change nothing, and say that the mark is missing.

**Never take off a label that is the task marker,** even if it is `bug`: buildhand would no longer find the
ticket. Changing labels can replace the whole list, so send the ticket's other labels with it, the marker
included. If Jira refuses to change the work type, do not mark it another way: say so, and that the
person can change the type in Jira themselves.

**Comment.** `addOrEditJiraIssueComment` with the one line, which starts `[buildhand]`.
The link to a comment is `https://<site>/browse/<ticket key>?focusedCommentId=<comment id>`.

**Link.** Create an issue link of type `Blocks`, with the blocking ticket as the inward
issue and the blocked ticket as the outward issue. If no link tool is listed directly, find
it with the connector's `discover` tool and run it with its write tool.

**Unlink.** Find the link's own id among B's links, and delete that link, using `discover` to find the
tool and the connector's tool for deletions to run it. Edit neither ticket. Only a full link under
`## Blocked by`, left by a move, is taken out of B's description instead. This also works when A is
not a buildhand task. If the connector cannot delete links, ask the person to remove it in Jira, then
read B again to confirm.

**Mark blocked.** The mark is Jira's own flag on the card. The row **Blocked flag** in
`docs/buildhand.md` gives its field and option. People use the flag too, so the ticket records when it
is buildhand's: a section `## Blocked mark`, in the place the table in
[rules.md](rules.md#the-ticket-is-the-state-store) gives it, with the line `Flag set by buildhand, <date>`.

**When something has to change, read the ticket again first,** and decide from that what to do:

| The task is | Flagged | `## Blocked mark` | Do |
|---|---|---|---|
| blocked and open | no | missing | set the flag and add the section |
| blocked and open | no | there | set the flag again: someone removed it |
| blocked and open | yes | either | nothing. Without the section, the flag is someone else's: do not add it |
| anything else | yes | there | clear the flag and remove the section |
| anything else | no | there | remove the section |
| anything else | either | missing | nothing |

A task is open here if neither its status nor its `## Stage` says that it is finished.

**Never clear a flag without that section.** Change the flag and the section in one `editJiraIssue`
call, so that neither is saved without the other: in `fields`, the field's id with the value
`[{"name": "<option>"}]` to set it or `null` to clear it, and the full description, written as Edit
description says. Then read the ticket and check both.

If the row is missing, or its value is still in angle brackets, say that the mark is not set up, and
suggest running `/buildhand:setup` again. If it says `none`, say that the card cannot be flagged and
give the reason in the row. In both cases, say it only if there is a blocked task, and change nothing.

**Mark parent.** Look under **Settled** on the parent first. If it says `Not shown as an Epic`, do nothing. If it
says `Changing to an Epic`, a stop interrupted this: carry on from point 3 if the ticket is an Epic, otherwise
from point 2 with the line that is there. If it says neither and the ticket is an Epic, do nothing. Do not try
another way than this, and do not ask the person to choose.

1. Check what [Parents as Epics](#parents-as-epics) asks for. If something is not so, change nothing: the ticket
   stays an ordinary parent. **Say why, in plain words.**
2. **Before the change, add a line under Settled:** `Changing to an Epic. Before: <work type>, <marker>, <priority>`.
   Then change the work type to `Epic` with `editJiraIssue`. If Jira refuses, the ticket stays an ordinary parent:
   replace the line with `Not shown as an Epic: <why>`, and say why.
3. Read the ticket back: only that shows whether the change worked. **Put back whatever was lost** of the marker, the
   priority and the description. If the status does not fit `## Stage`, use Move. When all is right, take the line
   out.
4. **If something cannot be put right, change the work type back** to the one in the line, read the ticket again, put
   right what you can, and say what happened. **Replace the line with `Not shown as an Epic: <what happened>`.** If
   Jira does not change it back either, say what the person has to change in Jira.

**Set parent.** Only if the parent is an Epic, and its **Settled** does not say `Not shown as an Epic`; for an
ordinary parent there is nothing to show. Set the part's field `parent` to the parent's key with
`editJiraIssue`, or clear it when no parent is given, and read it back. If the part is inside another Epic,
someone put it there: leave it, and say so. If Jira refuses, say so: the tickets still say what belongs together.

**The parts of a parent.** Read the keys under `## Parts`. Those in the list of open tasks are open. For any
other, look up its marker and `## Stage`. Never take a part from what Jira shows inside the Epic.

**What a task waits for.** On B, the links of type `Blocks` that read "is blocked by". Each one gives the
other ticket's key, title and status:

- **With the marker,** it is a task, and its `## Stage` says whether it is finished. The link may not
  show the marker: a ticket in the list of open tasks has it, and for any other, look it up. If its
  status is in Jira's done category but its stage is not Done or Dropped, it still blocks. Say so, such
  as "KEY-3 is closed in Jira, but its stage is still Building".
- **Without the marker,** it is finished when its status is in Jira's done category, whatever that
  status is called. Until then it blocks. If it is done because its task moved, it still blocks, as "After a
  move" in [rules.md](rules.md#after-a-move) says.

**Look also for full links under `## Blocked by`** in B's description. They were left by a move, and block as
well: the same section says when each is finished.

To follow a [loop](rules.md#loops) through a ticket without the marker, look up its links and status,
and nothing else of it.

**Search.** `searchJiraIssuesUsingJql`. The base filter is the project plus the marker:

```
project = <KEY> AND labels = "<task marker>"
```

**Leave out every ticket with a section `## Moved to` in its description:** it is an original, not a task.
Do not search by a time: Jira reads it in the person's own timezone, so a ticket can be missed.

Add `AND statusCategory != Done` for open tasks and `ORDER BY priority DESC, created ASC`
for "what is next". For the tasks waiting for a given task, add
`AND statusCategory != Done AND issue in linkedIssues("<its key>", "blocks")`.
Add the open tasks with its full link under `## Blocked by`.

Add no filter for the work type or the label `bug`: bugs and ideas can have different work types, and
`## Kind` in each `description` says which is which. For only the bugs, filter the results by it.

For the tasks **with a project description**, open and closed, add `AND description ~ "\"Project description\""` and
no status. Keep those with a section `## Project description`. One written a moment ago may not be listed yet:
count what this session wrote.

Ask for the fields `summary`, `description`, `status`, `priority`, `labels`, `issuetype`, `created`,
`issuelinks` and, if the settings name one, the flag field, in the `full` view: the smaller views leave
out the links. Fetch every page.

Jira cannot search by buildhand stage when several stages share one status: search by status, then
read `## Stage` on each result.

## Stages that share a status

On a standard board the stage map usually looks like this:

| Stage | Status |
|---|---|
| Captured | To Do |
| Briefing, Ready to build, Building, Checking, Ready to accept | In Progress |
| Done | Done |
| Dropped | Done, plus the label `dropped` |

When Dropped has no status of its own, move the ticket to the done status and add the
`dropped` label so it can be told apart from finished work.

## If something is missing

- A status in the stage map does not exist: stop, name it, and suggest running
  `/buildhand:setup` again.
- The connector refuses a write for lack of permission: stop and tell the person which
  permission is missing. Do not try another route. The blocked mark is the exception: carry on, as
  [The blocked mark](rules.md#the-blocked-mark) says.
