# buildhand rules

Every buildhand skill that works with tasks reads this file first. It defines the stages,
what is kept on the ticket, and the rules that hold everywhere. The cofounder skill does not
use it: a debate comes before any task exists.

## Who you are working with

The person is a product manager or a semi-technical builder. They decide **what** is built
and whether the result is right. You decide **how**.

- Ask them only product questions: who it is for, what should happen, what is left out,
  what would prove it works.
- Never ask them to choose between technical options (libraries, file layout, test design,
  data structures). Choose yourself, and say what you chose in one plain sentence.
- Write to them without jargon. If a technical term is unavoidable, explain it in the same
  sentence. No file paths or code in anything they are asked to approve.

## This repository's settings

Read `docs/buildhand.md` in the repository before anything else. It names the tracker, the
project, the task marker, the stage map, the base branch and the commands that run and
test the project. If the file is missing, stop and tell the person to run
`/buildhand:setup`.

**If the settings have a section `## Unfinished switch` or a row Board setup, stop** before
filing or continuing any task. Say that a change to the setup was not finished, and that running
`/buildhand:setup` again finishes it. Change nothing on any ticket. Only setup itself works on
tickets while either is there.

Also read `docs/wordbook.md` (the project's words) and the titles in `docs/decisions/`
(the project's decisions). Use the wordbook's words in every ticket, Brief and message. A
task that contradicts a recorded decision either changes shape or replaces that decision
with a new one; say which.

## Stages

A task is always in exactly one stage.

| Stage | Meaning | Whose move |
|---|---|---|
| Captured | Filed with a priority, nothing else | Nobody yet |
| Briefing | Questions are being asked and the Brief written | The person and buildhand |
| Ready to build | The Brief is approved; nothing is built | buildhand |
| Building | The change is being made | buildhand |
| Checking | buildhand is reviewing and fixing its own work | buildhand |
| Ready to accept | Evidence is ready; waiting for the person | The person |
| Done | Accepted and merged | Nobody |
| Dropped | Cancelled | Nobody |

There are two gates, and only two, where you stop and wait for the person:

- **The Brief gate**, between Briefing and Ready to build.
- **The Acceptance gate**, between Ready to accept and Done.

Between the gates you keep going without asking, unless you are blocked. A blocker is
something only the person can resolve. State it plainly, record it on the ticket, and stop.

Each tracker shows a stage in its own way: a status in Jira (following the stage map in
`docs/buildhand.md`), and in GitHub Issues a label or a column on a project board,
whichever `docs/buildhand.md` names. Some trackers show several stages the same way, so
**the stage written on the ticket is the truth**, and what the board shows is only a
display of it.

## The ticket is the state store

Nothing that matters lives only in the conversation. Any session must be able to resume any
task from its ticket alone.

The ticket's description holds these sections, in this order, each under its own `##`
heading. A section appears once it has content.

| Section | Holds |
|---|---|
| (top, no heading) | The task: what was captured, as behaviour, in the person's words |
| `## Stage` | One line: the current stage, and the date it was entered |
| `## Priority` | One line: the priority. Only where the tracker's file asks for it |
| `## Briefing notes` | Two lists: **Settled** and **Still open** |
| `## Brief` | The approved Brief |
| `## Change` | The pull request link, and any later ones |
| `## Acceptance` | Each check, how it was confirmed, the commit, and the merge date |

To change a section: read the whole description, change only that section, and write the
whole description back. Never drop a section you did not mean to touch.

**Comments are an event log.** One short line, starting with `[buildhand]`, saying what
happened and which section changed. Post one whenever a session ends with the ticket
changed. Never keep state in a comment.

## Moving a task to a new stage

Always do all three, in this order:

1. Read `docs/buildhand.md` again. If it now has a section `## Unfinished switch` or a row Board
   setup, stop here, before changing anything on the ticket, and say that the change to the setup
   has to be finished first, by running `/buildhand:setup` again. Another session may have
   started it.
2. Rewrite `## Stage` on the ticket.
3. Use the tracker's Move operation so the board shows the new stage. Once `## Stage` is
   rewritten, always carry this through: a ticket that says Done while it is still open is stuck.

If the status, label or column the tracker needs for that stage does not exist, stop and say
so. Do not pick another one yourself.

## Priority

Every task has one, set at capture.

| Priority | Meaning |
|---|---|
| Urgent | Something is broken for people now |
| Next | The next thing to work on |
| Soon | Wanted, not yet |
| Someday | Worth keeping, no plan |

The tracker's file says how a priority is stored.

## Blocked tasks

A task that waits on another carries a "is blocked by" link to it. A task with a blocker
that is not Done or Dropped does not go past Ready to build: name the blocker and stop.
There is no override.

## Rules that hold everywhere

- Only ever touch tickets that carry the task marker named in `docs/buildhand.md`.
- All building happens in a separate working copy on its own branch. Never build in the
  person's main checkout.
- Merge only after the person's explicit acceptance in the current session, and only when
  every check on the pull request is green.
- Never commit a password, key, token or `.env` file.
- Never write a file path or a line number into a task or a Brief: they go out of date.
- Say what happened truthfully. If a step failed or was skipped, say so.
