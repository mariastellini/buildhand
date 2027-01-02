---
name: setup
description: Set up buildhand in a repository, or check or change its setup. Use for "set up buildhand", "get started with buildhand", "check my buildhand setup" or "change my buildhand setup". Only where docs/buildhand.md exists (unless you have seen it, check first), also use for "switch to a project board", "switch back to labels", "move my tasks to Jira", "move my tasks to GitHub" or "move to another Jira project".
---

# Setup

Get a repository ready for buildhand, and leave the person with a clear checklist of what
is done and what remains. Setup can be run any number of times: it checks everything
again, lets the person keep or change each choice, and changes only what they agree to. Only
blocked marks are corrected without asking.

Read [`../../reference/rules.md`](../../reference/rules.md) first, for how to speak to the
person and what the stages are.

## What setup may and may not do

| Setup does itself | Setup only guides |
|---|---|
| Create a local git repository | Install software on the person's computer |
| Write the starter files in the repository, and the project description once the person confirms it | Create a repository on GitHub |
| Write a first automated test workflow | Connect the Atlassian connector |
| Add `.buildhand/` to `.gitignore` | Change the Jira project: its statuses, work types, priorities or board |
| Merge its own files into the project on GitHub, on one yes, as [Setup's files](../../reference/setup-files.md) says | |
| Create buildhand's labels in the GitHub repository, on a yes (GitHub Issues only) | Allow buildhand to change project boards |
| Create a project board, or add columns, priorities, a view and cards to one, on a yes (GitHub Issues only) | |
| When a choice changes, update buildhand's own open tasks to match, on a yes: the stage and priority written on the ticket, labels, cards, and in Jira the status, priority and marker | |
| Correct the blocked mark on buildhand's own tasks, without asking, and in Jira record on a yes which field holds the flag | |
| Mark the open bugs as bugs on the tracker, on a yes, when the way bugs are marked is new or changed | |
| Take away what the old choice put there, on a yes: stage and priority labels, the `## Priority` section, the old Jira marker, and buildhand's own cards on a board that is left behind | |
| When the tracker or the Jira project changes, move the tasks, on a yes: make a new ticket for each, note the new key on its pull request, and close its original with a link | |
| Finish closing an open task already marked Done or Dropped, on a yes, when tasks are updated for a changed choice | |
| Update the test command or the base branch in the automated test workflow when that choice changes, on a yes | |

Never install software for the person, never create a repository or change the Jira project
for them. In Jira, setup only ever creates tickets for tasks that move there, and edits tickets that
carry the task marker, or the originals of moved tasks, and only to follow a choice the person changed,
to mark a bug or to correct the blocked mark. Give exact steps, wait, then check again. The only things setup adds to their
GitHub account are the buildhand labels, an issue for each task that moves there and, if they choose a
project board, either a new board or what their own board lacks (columns, priorities, a priority field, a
view), with cards for their tasks. In the repository itself, it adds its own files. It adds all of these only
after they say yes. The only things it takes away are
its own: from open tasks, the stage and priority labels, the `## Priority` section, the old Jira marker
and an old mark of a bug;
from any task, a blocked mark that is out of date; and its cards on a board left behind, those of finished
tasks included.

Before writing any file, say what you are about to write and wait for a yes. One yes can
cover all the starter files together. That yes is for writing them: merging them has [one of its own](#3-finish).

## 1. Check everything, then show the checklist

Run every check before asking for anything, so the person sees the whole picture once. The
checks only read: ask no question and change nothing until the checklist has been shown.

If `docs/buildhand.md` has a section `## Unfinished switch`, do not check the labels, the board or
the Jira maps for check 5: mark it "unfinished", and say that a switch stopped part-way. Mark check 8
"unfinished" too, whatever the file holds. If its row Kind says `move`, mark check 4 "unfinished" too, and show
the link to the tracker that `## Tracker` names now, as an exception to [Showing the link to the tracker](#showing-the-link-to-the-tracker).

| # | Check | How |
|---|---|---|
| 1 | git is installed and this folder is a repository | `git rev-parse --is-inside-work-tree` |
| 2 | The GitHub command-line tool is installed and signed in | `gh auth status` |
| 3 | The repository exists on GitHub | `gh repo view` |
| 4 | A tracker is chosen and reachable | see step 4 below |
| 5 | The tracker is ready for buildhand | Jira: project readable and mapped. GitHub: issues on, display chosen, and its labels in place, or its board compared with the settings as in step 5 of [`github-board.md`](github-board.md), only reading. Both: how bugs are marked is recorded and still works, as in step 5c below, and what the blocked mark needs, as in point 1 of step 5d, is there, only reading |
| 6 | Changes are tested automatically | a workflow file under `.github/workflows/` runs the tests. One with a step named `No test command yet` is marked "not testing yet" |
| 7 | The project can be run and tested | run and test commands are known |
| 8 | The project description is settled | no part is missing, as [Which one counts](../../reference/project-description.md#which-one-counts) says |
| 9 | The starter files exist | `CLAUDE.md`, `docs/buildhand.md`, `docs/wordbook.md`, `docs/decisions/` |

Show the result as a short list with a plain mark for each: done, missing, or needs you. A project
description with a missing part is marked "not settled".
If the tracker is already set, show its link with this list, and the board's if there is
one, as [Showing the link to the tracker](#showing-the-link-to-the-tracker) describes.

**If `docs/buildhand.md` already named a tracker when this run started,** do two things before
fixing anything else:

1. Settle checks 1 to 4, as in points 1 to 4 of section 2 below. For GitHub Issues that includes
   issues being switched on; for Jira, the connector being there and the recorded project being
   readable. **If only the recorded tracker cannot be reached,** follow [When the old tracker cannot be
   reached](move-tasks.md#when-the-old-tracker-cannot-be-reached): it explains why, and offers to try
   again or to switch without the old tasks. If a move is unfinished (the section `## Unfinished switch` has
   a row Kind that says `move`), leave check 4 to section 5 of [`move-tasks.md`](move-tasks.md), which looks
   at both places. If one of them cannot be settled now, ask no choices and resume no switch: go to
   [Finish](#3-finish).
2. Follow [`change-choices.md`](change-choices.md). It finishes a switch or a move that stopped part-way, or
   goes through every choice with its current answer filled in.

**If this ended a move,** follow [After a move](#after-a-move) instead of the next sentence.

Then work through what is not done, top to bottom.

### After a move

When a move ended in this run, finished or called off, do these in order:

1. Do checks 4, 5 and 8 again for the tracker now in `docs/buildhand.md`.
2. If the move had stopped in an earlier run, ask whether they also want to go through the choices now. On a
   yes, do section 2 of [`change-choices.md`](change-choices.md). If the move began in this run, they have been
   through them: do not ask.
3. Work through what is not done, as below. The move settled the display or the project, the marker and the
   maps: use what is recorded, and do not ask about them in steps 4 to 5b.
4. [Finish](#3-finish).

## 2. Fix what is missing

**1. git.** If git is missing, give the install steps for their system and wait. If the
folder is not a repository, offer to create one (`git init`) and do it on a yes.

**2. The GitHub tool.** If `gh` is missing, give the install steps for their system. If it
is not signed in, ask them to run `gh auth login` themselves and follow its prompts. Never
handle their password or token.

**3. The GitHub repository.** If there is none, explain in two sentences what it is for,
then give the steps to create one on github.com (name, private or public, no starter
files) and the two commands that connect this folder to it. Wait, then check again.

**Then find the base branch,** unless `docs/buildhand.md` already records it. It goes into the settings and the
automated test workflow, whenever they are written. It is the default branch on GitHub:
`gh repo view --json defaultBranchRef --jq .defaultBranchRef.name`. If that prints nothing or `null`, the repository is empty:
use the branch this folder is on (`git symbolic-ref --short HEAD`), or `main` if it is on none.

**4. The tracker.** If `docs/buildhand.md` already names a tracker, use it. Otherwise ask
where the person wants their tasks to live, and recommend one:

| Tracker | Recommend it when |
|---|---|
| GitHub Issues | They have no tracker yet, work alone or in a small group, or the project is open source. Nothing else to connect. |
| Jira | Their team already plans its work in Jira. |

- **GitHub Issues** needs only checks 2 and 3. Confirm issues are switched on for the
  repository (`gh repo view --json hasIssuesEnabled`); if not, give the steps to switch
  them on in the repository's settings, wait, then check again. Once issues are on, the
  tracker is set: show its link, if this run has not shown it yet, before going on to the
  display.
- **Jira** needs the Atlassian connector. If no Jira tool is available in this session,
  tell the person to add the Atlassian connector in Claude Code's connector settings and
  sign in, then start a new session and run `/buildhand:setup` again. The remaining
  Jira steps need it, so stop here and go to [Finish](#3-finish). If Jira was already the recorded
  tracker, [When the old tracker cannot be reached](move-tasks.md#when-the-old-tracker-cannot-be-reached)
  says what else to offer.

**5a. GitHub Issues: the display.** First settle how each task's stage and priority are
shown.

- **`docs/buildhand.md` already named GitHub Issues as the tracker when this run started, or a move in
  this run ended there:** the person has already settled this choice, in
  [`change-choices.md`](change-choices.md) or in the move, so do not ask again. Use the setting **Stages and priorities shown with**. If there is no such
  setting, it is labels: do not add the setting.
- **Otherwise, ask.** Say that every task is an issue in the repository either way, and
  recommend one:

  | Display | What it is | Recommend it when |
  |---|---|---|
  | Labels | Each issue in the repository's list carries a label for its stage and one for its priority. Nothing else to set up. | They work alone, or want the quickest start. |
  | A project board | Each issue is also a card on a GitHub Project, in a column for its stage, showing its priority. Needs one more permission. | They want to see at a glance where everything stands, or share progress with others. |

Then prepare the one they chose, and only that one. Record the choice in
`docs/buildhand.md` when it is written.

*Labels.* buildhand needs twelve labels in the repository: the task marker (`buildhand`, unless a move
chose another), six stage labels, four priority labels and `blocked`, as listed in
[`../../reference/tracker-github.md`](../../reference/tracker-github.md). Read the ones there with
`gh label list --limit 1000`. List the ones that are missing, explain in one sentence that labels are how
the issue list shows each task's stage and priority and whether it is blocked, and create them with
`gh label create` on a yes. There is no stage map to agree: every stage has its own label.

*A project board.* Follow [`github-board.md`](github-board.md). It checks the permission,
asks whether to create a board or use one they have, agrees the maps, and adds what is
needed on a yes. If the person changes their mind and prefers labels before any board has
been recorded, prepare the labels instead; after that, they change it through
[`change-choices.md`](change-choices.md). As soon as the board is ready, show its link
together with the tracker's.

**5b. Jira: the project.** Ask for the project's key (the letters before the number in a
ticket, such as `SHOP` in `SHOP-12`), or offer a list of the projects they can see. Read
the project's statuses, work types and priorities. Once the project can be read, the
tracker is set: show its link, if this run has not shown it yet. If the three things below were
already recorded when this run started, or a move in this run ended in Jira, they were settled in
[`change-choices.md`](change-choices.md) or in the move: do not ask again. Otherwise settle them:

- **The stage map.** Follow [Mapping stages to statuses](#mapping-stages-to-statuses).
- **The task marker.** The default is the label `buildhand`, which needs no admin rights.
  Never use the label `bug`: it marks bugs.
  If the project already has a work type that is clearly meant for this kind of work, or
  the person wants a dedicated one and can create it, offer that and explain the trade:
  a work type gives cleaner board filters, a label works for everyone today.
- **The priority map.** Match Urgent, Next, Soon and Someday to the project's own
  priorities, highest to lowest. Show the match and let them change it.

**5c. How bugs are marked.** This is not a question: work out which way can be used, and say which one
it is and why. It is recorded as **Bugs marked with** in the tracker's table in `docs/buildhand.md`.

- **GitHub Issues:** always the label `bug`. Look for it among the repository's labels; GitHub
  takes `Bug` and `bug` for the same label. If it is missing, it has to be created:
  `gh label create bug --repo <owner/name>`.
- **Jira:** the work type `Bug`, Jira's own, if all of these are true:
  - the task marker is a label. If it is a work type, buildhand finds its tasks by that type, so a bug
    cannot have another;
  - the project has a work type named Bug, and it is not a sub-task;
  - a ticket of that type can have a priority and every status in the stage map, and needs no field that
    buildhand does not fill in.

  Otherwise the label `bug`. Say which of these is not true.

**If the task marker is itself the label `bug`,** buildhand cannot tell a bug's mark from it. Before
recording anything here, ask for a different marker and change it through
[`change-choices.md`](change-choices.md), which brings the open tasks along. If the person keeps it, leave
the row out and say that bugs are not marked.

Find the open tasks with the tracker's Search operation. On GitHub it finds out who opened each issue before
reading it, and leaves out those of strangers: **never count, read or mark a stranger's issue here,** not
even in the first checklist.

Compare this with the settings. If the row is missing, the repository was set up before bugs were marked.
If the row, the label or the mark of an open bug is missing or different, list what will be done, with the
number of tasks, and **wait for a yes**. A parent that is an Epic lacks the work type `Bug` rightly, as
[the mark of a bug](../../reference/tracker-jira.md#the-mark-of-a-bug) says. In a first setup, ask for it
together with the labels or the board.
Then, in this order:

1. Create the label if it is needed and missing.
2. Write the row. If `docs/buildhand.md` does not exist yet, write it with the starter files.
3. Use Set kind on each open task whose `## Kind` says Bug and whose mark is missing or is the old one.
   **Leave every task without a `## Kind` as it is:** it counts as an idea until the person says that
   it is a bug.

If they say no, bugs are still filed, without a mark.

**5d. The blocked mark.** This is how the tracker shows that a task waits for another. Do this on every
run, once the display or the project is settled. buildhand works without the mark, so nothing here
holds up the rest.

1. **Check what the mark needs.**
   - **GitHub Issues:** the label `blocked`, in any capitals, in
     `gh label list --repo <owner/name> --limit 1000`. If it is missing and was not already turned
     down in this run, offer to add it, and on a yes run
     `gh label create blocked --repo <owner/name>`. If it was already there, and an open task carries it
     without being blocked, say before point 2 that buildhand uses this label and takes it off.
   - **A project board, as well:** the cards have to show labels. In [the board's
     details](github-board.md#reading-the-boards-details), look for `Labels` among the `visibleFields`
     of the view in the board link. If the link names none, use the first view with layout
     `BOARD_LAYOUT`, or the first view of any layout if there is no such view. If it is not there, give
     the steps: open the view, then **View**, **Fields**, choose **Labels**, and save.
   - **Jira:** the row **Blocked flag** in `docs/buildhand.md`. On every run, whatever it says, follow
     [Finding Jira's flag](#finding-jiras-flag): what can be edited may have changed, or the marker.
2. **Correct the marks,** if `docs/buildhand.md` already named a tracker when this run started. Skip
   this while it has a section `## Unfinished switch` or a row Board setup. Otherwise list the open
   tasks with Search, use Mark blocked on each, and say in one line which were corrected. This needs
   no yes of its own.

   Then take marks off closed tasks. Look only at tickets with the task marker, and use Mark blocked on
   each one found:
   - **GitHub Issues:** `gh issue list` with `--state closed --label "<task marker>" --label blocked`, as
     [Lists of issues](../../reference/github-authors.md#lists-of-issues) says, leaving out strangers'.
   - **Jira,** if a flag field is recorded: the marker's filter with
     `AND statusCategory = Done AND cf[<number in the field's id>] is not EMPTY`. Only flags with
     buildhand's note come off.

**6. Automated tests.** Do step 7 first: the test command goes in here. If no workflow runs the tests, offer to write
one. Adapt
[`starter/test-workflow.yml`](starter/test-workflow.yml) to the project's language and its
test command, put in the base branch, and explain in one sentence what it does: every proposed change is tested
before it can be accepted. Change a workflow that already runs the tests only when the person
changed the test command or the base branch and said yes to updating it.
Keep the line `Written by buildhand's setup` at the top of the file.

**Only if the project has no tests, or step 7 finds no test command,** say so plainly and write the workflow anyway,
with one step named `No test command yet` in place of the tests. It prints that nothing is tested yet, and
passes: a step that fails would keep setup's own files from being merged. **Once a test command is known, put it
there instead,** on a yes, in any later run.

**7. Run and test commands.** Work them out from the project (its package file, its
README, its build files). Try each one. Show what you found and ask the person to confirm,
or to tell you how they normally start it. Do not ask about a command already recorded: it was
kept or changed with the other choices. If the project is empty, record them as "not
yet decided" and say the first task will set them.

**8. The project description.** Look again at [which one
counts](../../reference/project-description.md#which-one-counts): a switch or a move may have been finished since
the checklist. If it is not settled, say in one sentence what it is for: buildhand asks about,
builds and checks every task with it in mind. Then follow
[Asking for it](../../reference/project-description.md#asking-for-it). Its yes also covers writing the file. If the
person skips it, go on: it stays "not settled", and the next run offers it again. Do not offer it here if it was
kept, changed or left with the other choices in this run.

**9. Starter files.** Write any that are missing, from the files in
[`starter/`](starter/), filling in what you learned above. In `docs/buildhand.md`, keep only
the tracker in use and, for GitHub Issues, only the display in use. Step 5a may have
written that file already, in this run or an earlier one, to record a board: if so, fill in
what is still in angle brackets. Never overwrite a file that
exists: for an existing `CLAUDE.md`, add the buildhand section from
[`starter/project-index.md`](starter/project-index.md) at the end if it is not there. Also add
`.buildhand/` to `.gitignore`.

| Starter file | Written to |
|---|---|
| [`starter/project-index.md`](starter/project-index.md) | `CLAUDE.md` |
| [`starter/buildhand.md`](starter/buildhand.md) | `docs/buildhand.md` |
| [`starter/project-description.md`](starter/project-description.md) | `docs/project-description.md`, only in step 8 |
| [`starter/wordbook.md`](starter/wordbook.md) | `docs/wordbook.md` |
| [`starter/decisions-README.md`](starter/decisions-README.md) | `docs/decisions/README.md` |
| [`starter/first-decision.md`](starter/first-decision.md) | `docs/decisions/<today>-work-is-carried-by-buildhand.md` |

In `CLAUDE.md`, take the opening sentences from the project description. Without a settled first part, leave them
out, and without the file, leave out its line under "Read these first".

For the wordbook, ask the person for the three to five words that matter most in their
project and what each means, and write those as the first entries.

## Showing the link to the tracker

On every run, show the person a link to their tracker at two moments:

1. **As soon as the tracker is set.** If the first checks find it already set, that is
   with the first checklist. Otherwise it is the moment step 4 (GitHub Issues) or step 5b (Jira)
   sets it.
2. **In the final summary.** Show the same link again, even if the first was only just
   shown.

The tracker is **set** when the person has chosen it, in this run or an earlier one, and
this run has confirmed it can be used:

- **GitHub Issues:** the repository can be reached and issues are switched on. The labels
  or the board can still be missing.
- **Jira:** the project is known and can be read. The maps can still be unsettled.

Form the link as the tracker's file, listed in
[`../../reference/tracker.md`](../../reference/tracker.md), describes. Write the address out
in full, and say in a few words that it opens the whole tracker, including tickets that
are not buildhand's.

**With a project board,** show a second link, to the board, wherever you show the link to the
tracker, and say that it opens the board. Show it from the moment the board is recorded in
`docs/buildhand.md`, in this run or an earlier one. If the board turns out to be gone or
closed, show no link to it and say so. While the settings have a section `## Unfinished switch`,
or the board link is `not created yet`, show no link to the board.

After a move, the link in the final summary is to the new tracker.

Until the tracker is set, show no link to it. A GitHub repository on its own does not mean
GitHub Issues was chosen.

## Mapping stages to statuses

This applies to Jira only. buildhand has eight stages. Map each to a status the project
already has. Several stages may share one status: the exact stage is always written on the ticket.

1. List the project's statuses.
2. Propose a map. Match by meaning, not by name. On a standard board:

   | Stage | Status |
   |---|---|
   | Captured | To Do |
   | Briefing, Ready to build, Building, Checking, Ready to accept | In Progress |
   | Done | Done |
   | Dropped | Done, with the label `dropped` |

   Where the project has more statuses (a review status, a cancelled status, a backlog),
   use them for the stage they fit best.
3. Show the map and let the person change it.
4. **Recommend the missing statuses.** List the stages that share a status, and say what
   adding a status for each would give them: the board would show at a glance which tasks
   are waiting for them (Ready to accept) and which buildhand is working on. Give the
   click-by-click steps to add a status to their board. Make clear this is optional, can
   be done later, and that running setup again will pick the new statuses up.

## Finding Jira's flag

This only reads the project. Look for the field called "Flagged", for the work type buildhand's tasks
have. If bugs are marked with the work type `Bug`, look for that type too: Flagged listed for either counts
as found. Ask in this order, and stop at the first real answer:

1. **What can be edited.** Call `getJiraIssue` with `includeEditableFields` on a ticket of that work type.
   **An answer without any editable fields means that you could not tell,** never that the field is not
   offered: go on to 2. Do the same if there is no such ticket.
2. **What the work type has.** With the connector's `executeRead`, get the work type's id from
   `listJiraProjectIssueTypesMetadata`, then its fields from `getJiraIssueTypeMetaWithFields`, with
   `requiredFieldsOnly: false` and `maxResults: 200`. Fetch every page. This list is for creating a
   ticket, so only finding Flagged there counts: **if it is missing, you still could not tell.** If a flag is
   refused later, the mark's own rule covers it.

| The answer | Record as **Blocked flag** |
|---|---|
| Flagged is listed | its id and its option, such as field `customfield_10021`, option `Impediment` |
| 1 lists fields, but not Flagged | `none: not on the edit screen` |
| 1 could not tell, and 2 does not list Flagged | nothing: leave the row as it is, or out if there is none. Say that you could not tell, and that setup will look again once there is a task |

If that differs from the row, or the row is missing or still in angle brackets, say what you found, and
write the row on a yes, or with the other settings in step 9 if the file does not exist yet.

If it is `none`, say that the flag is not on the project's edit screen, that a Jira administrator can add
"Flagged" there, and that running setup again then picks it
up. Until then blocked tasks are not flagged, and everything else works.

## 3. Finish

Finish this way on every run, including when setup stops early or the person asks to stop.

1. Show the checklist again with its final marks. If the tracker is set, show its link
   again, and the board's if there is one. If it is not, show no link and say what is
   still needed: a tracker still needs to be chosen, or the chosen one still needs a
   named step, such as switching issues on or adding the Atlassian connector.
2. **See whether setup's files are merged,** as [Are they merged?](../../reference/setup-files.md#are-they-merged)
   says, if any are in the folder. Do this on every run, also when this one wrote nothing. If any are not,
   [make the offer](../../reference/setup-files.md#make-the-offer), with these two choices:
   - **Merge them now** (recommended): on a yes, follow [Merge them](../../reference/setup-files.md#merge-them).
     Then say that they are merged, or what stopped it.
   - **Review them first:** change nothing. Say that **nothing can be built until these files are merged**, that
     they can already file and brief tasks, and that buildhand will offer again before the first build.
3. If this run changed files that are merged already, such as the settings, offer to commit those changes on a
   branch and open a pull request, or to leave them for the person to review first. Do not commit without a yes.
   **After a switch or a move,** whichever offer was made,
   say that the new settings and the open tasks now belong together: any other copy of the
   repository, and this one on a branch without the new settings, still looks for tasks the old
   way until the change is merged. Recommend merging it before filing or continuing a task
   anywhere else, and do not move this checkout off the new settings before then.
   **If the settings are the same as the committed ones after a move,** say that there is nothing to commit,
   and leave this advice out.
   If a switch or a move is unfinished, offer no commit: say that running setup again finishes it.
4. Say what is still theirs to do, if anything, as a numbered list. If setup's files are not merged, that is on it.
5. When everything is done, or only the project description is not settled, nothing is tested yet or setup's files
   are not merged, tell them the two commands they will use: `/buildhand:capture` to file a bug or an idea, and `/buildhand:continue <key>` to work on one.

## Running setup again

On a repository that is already set up, setup checks the same nine things and shows the
link to the tracker, and to the board if there is one, both with the first checklist and in the
final summary, even when nothing needs fixing.

Then, as [`change-choices.md`](change-choices.md) says, it finishes a switch or a move that stopped
part-way, or goes through every choice in turn with the current answer filled in. A project
description that is not settled is offered with them. The person
keeps or changes each one. If they keep them all, no setting changes, and no task
changes except a blocked mark that was out of date. If they change how tasks are shown or found, every open task follows, with the same stage and priority.
If they change the tracker or the Jira project, the tasks move there, as [`move-tasks.md`](move-tasks.md)
says: each open one gets a new ticket, and finished and dropped ones stay in the old tracker.
Tasks on GitHub always stay in the repository that holds the code.

After that it offers to add whatever is still missing, such as a label, a column or the mark of a bug. It
never rewrites the wordbook or the decisions.
