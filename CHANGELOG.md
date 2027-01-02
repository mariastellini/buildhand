# Changes

What changed in each version of buildhand, newest first. The README says
[how to get a new version](README.md#updates).

## Unreleased

- buildhand can carry a task that changes only the settings of an outside tool, such as a tracker or a chat
  app. It closes without a pull request. The Brief lists every change, and buildhand shows what each setting
  is now and will become, and asks for your yes, before it changes it.
- If one of these changes fails or you say no, buildhand stops, says what is live, and lets you try again, skip
  it, change the Brief or undo what was made. If it cannot make a change itself, it guides you through it.
- Dropping such a task lists what is live and offers to undo each change.
- A task that needs both files and outside settings is split in two. No task changes what
  buildhand itself relies on, such as its board columns and labels: buildhand points to setup instead.
- buildhand knows what your project is. A project has a short description: what it is and who it is for, how
  people get it and use it, and what it is deliberately not. Setup drafts it from what is in the repository,
  asks about the rest, and saves it once you confirm it.
- You can skip the description. Setup shows it as not settled, and the next Briefing asks for it first.
- If a task goes against the description, Briefing says so before anything else. If a task changes the
  description, the Brief shows the new wording, and both change together.
- In a project that already uses buildhand, run `/buildhand:setup` again to add the description, or confirm it in
  the next Briefing.
- In the Claude desktop app, a session's name now starts with the repository's name on GitHub, such as
  "buildhand | 12: Debate a direction with a cofounder". A session that buildhand named before gets the new
  format the next time you continue a task in it. A name you chose yourself stays as it is.
- Setup ends with two choices for the files it wrote: merge them now, on one yes, or review them first. It says that
  nothing can be built until they are merged. In a brand-new project they become its first version on GitHub.
- A build no longer starts without setup's files. It waits, and buildhand says why and offers to merge them. Your
  other files are never taken.
- In a project without a test command, the automated test workflow that setup writes now passes, and says that nothing
  is tested yet. The command goes in as soon as one is known.
- Setup finds out the project's base branch instead of assuming `main`.

## 0.3.0

- The tracker shows which tasks are blocked: with a "blocked" label on GitHub, and with the flag on the
  card in Jira. buildhand keeps this up to date, and corrects it whenever it reads the open tasks. In
  Jira, it never removes a flag that someone else set. On GitHub, a "blocked" label added by hand to a
  task that is not blocked comes off.
- Run setup again in a repository that already uses buildhand, to add the label or find Jira's flag.
- Capture says whether it thinks a task is a bug or an idea, and you can correct it then or later. A
  bug's task records what happened, what was expected and how to make it happen again.
- Bugs are marked on the tracker: with a "bug" label on GitHub, and with Jira's own Bug type, or a "bug"
  label in a Jira project that cannot use that type. Run `/buildhand:setup` again to turn this on in a
  repository that is already set up.
- The Brief for a bug explains its cause in the part you approve. If buildhand cannot make the bug happen,
  you choose: wait for more detail, drop it, or go ahead on a best guess.
- Ask what is next, and bugs are marked. You can also ask for only the bugs. Priority alone still sets the
  order, and tasks filed before this count as ideas until you say that one is a bug.
- When a task is split, you can keep it open as the parent of its parts, or drop it as before.
  buildhand always offers both and recommends one. A parent holds a short Brief for the whole, which you
  approve once.
- On GitHub a parent shows its parts as sub-issues, with how many are finished. In Jira it is an Epic with the
  parts inside it, or an ordinary ticket that lists them where Jira does not allow that.
- Continue a parent to see its plan and choose a part. You can add a part, make one a separate task, or drop
  the parent and decide about each part. It closes by itself when no part is open, with a note that repeats
  the checks.
- Setup can move your open tasks from GitHub Issues to Jira, from Jira to GitHub Issues, or from one
  Jira project to another. Each gets a new ticket with the same stage, priority and pull request, a bug
  stays a bug, parents keep their parts, and the original is closed with a link. Finished and dropped tasks
  stay in the old tracker.
- buildhand starts only when you clearly ask for it. Describing a problem, asking for an opinion, or saying
  "what is next" about something else, should no longer start it. Claude still decides what counts as a clear
  request, so a wrong start is still possible.
- General words about tasks or the setup, such as "add a task", "continue 12" or "switch to a project board",
  should start buildhand only in a project that uses it, unless you name buildhand. A cofounder debate starts
  in any project, and so do the commands when typed.
- Setup no longer starts by itself when a project is not set up. You are told to run `/buildhand:setup`.

## 0.2.0

- Cofounder checks who wrote an issue, comment or pull request on GitHub before reading it, and
  ignores what strangers wrote. Ask it to debate something a stranger wrote, and it treats the text as
  a claim to challenge.
- buildhand helps you see which tasks depend on each other. Capture records a dependency you mention, and
  Briefing suggests the ones it finds.
- Ask what is next, and you see up to five ready tasks, then every blocked task with what it waits for.
- When a task is split or dropped, buildhand asks what happens to the tasks waiting for it before any is
  released.
- You can have a link between tasks removed. buildhand refuses links that would make tasks wait on each
  other.
- In Jira, a linked ticket that is not a buildhand task blocks until Jira shows it as done.

## 0.1.0

The first numbered version.

- Setup prepares a repository and its tracker, GitHub Issues or Jira. Run it again to change
  your choices.
- Capture files an idea or a problem as a task with a priority.
- Continue takes a task from Briefing to Done, and stops for you twice: to approve the Brief and to
  accept the result.
- Cofounder debates a direction with you before any task exists.
- On GitHub, stages and priorities are shown with labels or on a project board.
- On GitHub, setup, capture and continue act only on what the owner and collaborators write.
  Cofounder does not check this yet.
