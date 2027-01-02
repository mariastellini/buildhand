# Changes

What changed in each version of buildhand, newest first. The README says
[how to get a new version](README.md#updates).

## Unreleased

- Capture says whether it thinks a task is a bug or an idea, and you can correct it then or later. A
  bug's task records what happened, what was expected and how to make it happen again.
- Bugs are marked on the tracker: with a "bug" label on GitHub, and with Jira's own Bug type, or a "bug"
  label in a Jira project that cannot use that type. Run `/buildhand:setup` again to turn this on in a
  repository that is already set up.
- The Brief for a bug explains its cause in the part you approve. If buildhand cannot make the bug happen,
  you choose: wait for more detail, drop it, or go ahead on a best guess.
- Ask what is next, and bugs are marked. You can also ask for only the bugs. Priority alone still sets the
  order, and tasks filed before this count as ideas until you say that one is a bug.
- When a task is split, you can keep the original open as the parent of its parts, or drop it as before.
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
