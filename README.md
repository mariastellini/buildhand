# buildhand

You make the product decisions. buildhand does the engineering process.

buildhand is a Claude Code plugin for anyone who wants to decide what gets built without
running the engineering process themselves. It carries one task at a time from an idea to a merged change, and stops for you only twice:

1. **The Brief.** buildhand asks you questions until it can write down what will be built
   and what will not. You approve it.
2. **Acceptance.** buildhand shows you evidence that the work does what the Brief said,
   and offers to walk you through trying it. You accept it, and buildhand merges.

Everything in between (building, testing, checking its own work) runs without you. You are
never asked to approve a technical decision. Only a
[change in an outside tool](#when-the-change-is-in-another-tool) also needs your yes each time, because
it is live at once. Getting accepted changes to the people who use your project is
[a separate step](#getting-changes-to-people), which starts only when you ask for it.

## The five commands

| Command | What it does |
|---|---|
| `/buildhand:setup` | Prepares a repository and its task tracker. Run it first; run it again any time to check it or change your choices. |
| `/buildhand:cofounder` | Debates a direction with you until you commit to a decision, before any task exists. Works even before setup. |
| `/buildhand:capture` | Files a bug or an idea as a task with a priority. |
| `/buildhand:continue 12` | Takes a task forward to the next decision that is yours. |
| `/buildhand:release` | Releases everything you accepted to the people who use the project, on one yes. |

## How a task moves

| Stage | Meaning | Whose move |
|---|---|---|
| Captured | Filed with a priority | Nobody yet |
| Briefing | buildhand is asking questions and writing the Brief | You and buildhand |
| Ready to build | You approved the Brief | buildhand |
| Building | buildhand is making the change | buildhand |
| Checking | buildhand is reviewing and fixing its own work | buildhand |
| Ready to accept | Evidence is ready and waiting for you | You |
| Done | Accepted, and merged if files changed | Nobody |
| Dropped | Cancelled | Nobody |

The ticket holds everything about a task, so you can stop at any point and pick it up in a
new session with `/buildhand:continue`. In the Claude desktop app, the session is then named after
the repository and the task, such as "buildhand | 12: Debate a direction with a cofounder", unless you chose
its name yourself.

## What your project is

buildhand keeps a short description of your project: what it is and who it is for, how people get it and use
it, and what it is deliberately not. It holds facts only, no plans and no list of features.

- **Setup drafts it** from what is in the repository and asks you about the rest. Nothing is saved until you
  confirm it. Run setup again to change it.
- **You can skip it.** Briefing then asks for it before anything about the task, and you can skip it there too.
  A description you confirm in Briefing counts at once, and is added to your files with the next change that is
  merged.
- **Tasks are held against it.** If a task is something your project is deliberately not, or is for other people or
  another purpose, Briefing says so first. You change the task, change the description or drop the task.
- **It changes together with the work.** If a task changes the description, its Brief shows the new wording, which
  counts once that task is finished.

## Bugs and ideas

Every task is either a bug, something that does not work as it should, or an idea. buildhand says which it
thinks it is when you capture it, and you can correct it then or at any time later.

- **Capturing a bug** records what happened, what you expected and how to make it happen again. If you do
  not know one of these, the task says so and is still filed.
- **On the tracker,** a bug carries a "bug" label on GitHub. In Jira it uses Jira's own Bug type, or a
  "bug" label in a project that cannot use that type. Setup tells you which, and why.
- **In Briefing,** buildhand makes the bug happen and finds its cause before it proposes a fix. The Brief
  you approve explains the cause in plain words. If it cannot make the bug happen, you choose: wait for
  more detail, drop it, or go ahead on a best guess, which the Brief then says is unconfirmed.
- **The order stays yours.** Bugs are marked when you ask `/buildhand:continue` what is next, but only the
  priority sets the order, and bugs go through the same stages as ideas. You can also ask for only the bugs.

Tasks filed before buildhand marked bugs count as ideas until you say that one is a bug. If your repository
was set up before then, run `/buildhand:setup` again to have bugs marked on the tracker.

## When a task is too big

If a task is more than one change you can try on its own, buildhand suggests splitting it into parts during
Briefing. It offers two choices each time, and recommends one with a reason:

- **Keep the task as the parent of its parts.** You approve a short Brief for the whole once: the goal,
  what is left out, the parts, and how to know the whole works. Each part still gets its own Brief and
  acceptance.
- **Drop the task,** so that only the parts remain.

If a part turns out too big as well, its smaller parts take its place under the same parent.

A parent stays in Building until it closes. Continue it to see its plan and where each part stands, and to
choose a part. While it is open, you can add a part or make a part a separate task. If you drop the parent,
buildhand asks about each unfinished part.

A parent closes by itself when no part is open. Its closing note names the parts that were dropped and repeats
the checks for the whole, so that you can try them. You are not asked to accept the whole.

On GitHub, a parent shows its parts as sub-issues, with how many are finished. In Jira it becomes an Epic with
the parts inside it. Where Jira does not allow that, it stays an ordinary ticket that lists its parts, and
buildhand says why. A bug that becomes an Epic loses Jira's Bug type, but its ticket still says that it is a
bug, and its parts are bugs too.

## When the change is in another tool

Some tasks change no file, only the settings of an outside tool, such as your tracker or a chat app. They
go through the same stages and close without a pull request. Such a change is live as soon as it is made, so:

- **The Brief lists every change,** and nothing changes before you approve it.
- **buildhand asks before each one.** It shows what the setting is now and what it will become, and waits for
  your yes.
- **If one fails, or you say no,** buildhand stops and says what is live and what is not. You choose: try again,
  skip it, change the Brief, or undo what was made.
- **If buildhand cannot make a change itself,** it tells you what to change and where, and checks the result. If it
  cannot look, the task says that it rests on your word.
- **You see the proof in the conversation.** The ticket gets one plain line for each change, without
  screenshots, names or addresses. If an old value is private, buildhand keeps it off the ticket and tells you first,
  because a later session could then not put it back by itself.
- **If you drop the task,** buildhand lists what is live and offers to undo each change.

A task that needs both files and outside settings is split in two. No task changes what buildhand itself relies
on, such as its board columns and labels. `/buildhand:setup` changes which ones buildhand uses. To rename a
column or change your Jira project, do it in the tool, then run setup so that the settings match.

## Getting changes to people

Accepting a change adds it to your project. Whether people have it yet depends on the project, so buildhand keeps
an answer to that in its settings.

- **Setup asks how your changes reach people.** It works out what it can from the project, says it in plain words,
  and you confirm or correct it. You can skip this: the first release then asks.
- **Before you accept a change,** buildhand says whether merging puts it live, or that it does not know. After a
  merge that is not live yet, one line says how many accepted changes are waiting.
- **`/buildhand:release` shows what goes out,** how and to whom. That is everything accepted since the last
  release, and anything else that was merged. You say yes once. buildhand makes the release and checks that it
  arrived. It guides you through any step that needs a password or an account only you can use.
- **If a release fails part-way,** buildhand stops, and says what reached people and what did not. You choose: try
  again, file it as a bug, or leave it for now. The next release then starts by saying that the last one was not
  finished.
- **If there is no way to release yet,** buildhand suggests one, with the reason and what it costs, and files
  setting it up as a task if you agree.

To remember an unfinished release, buildhand keeps a short note in your repository on GitHub, outside your files
and branches. It is removed once the release is finished.

## When one task waits for another

Some tasks cannot be built until another is finished. buildhand calls this a dependency, and records it
as a link between the two.

- **Finding them.** Mention a dependency when you capture a bug or an idea, and buildhand records it. During
  Briefing, it looks for others and suggests them. It adds a link only after you say yes.
- **Seeing them.** Ask `/buildhand:continue` what is next. It shows up to five tasks that are ready, then
  every blocked task with what it waits for.
- **Seeing them on the tracker.** A blocked task has a "blocked" label on GitHub, and a flag on its
  card in Jira. Open the task to see what it waits for. Nothing runs in the background: after you
  change something by hand, the mark is corrected the next time a buildhand command reads the open
  tasks. Adding or removing the mark yourself does not change whether a task is blocked. On GitHub, a
  "blocked" label you add to a task that is not blocked comes off. In Jira, buildhand never removes a
  flag that someone else set.
- **Closing a task by hand in Jira** does not release the tasks waiting for it: its stage on the ticket
  decides. When buildhand finds one, it says so.
- **While a task is blocked,** you can still go through its Briefing. It cannot be built until the task
  it waits for is finished, and there is no way to override that.
- **When a task is split or dropped,** buildhand settles with you what happens to the tasks waiting for
  it, before any of them is released. A task can wait for a whole parent, or only for certain parts.
- **If a link is wrong,** ask for it to be removed. buildhand notes your reason on the task.
- **Tasks cannot wait on each other.** buildhand refuses a link that would cause that, shows you the
  loop and asks which link is wrong.

In Jira, a linked ticket that is not a buildhand task also blocks, until Jira shows it as done. buildhand
names it, but never changes it and never creates a link to one.

buildhand does not plan around dependencies: the order of the work and the priorities stay yours.

## What you need

- [Claude Code](https://claude.com/claude-code)
- A GitHub account and the GitHub command-line tool (`gh`)
- Somewhere to keep your tasks. Pick one:

| Tracker | Choose it when | Also needs |
|---|---|---|
| GitHub Issues | You have no tracker yet, or the project is open source | Nothing more, or one extra permission if you want a project board |
| Jira | Your team already plans its work in Jira | The Atlassian connector in Claude Code |

With Jira you do not need admin rights, except that in some projects an administrator has to
make the flag editable before blocked tasks can be flagged. buildhand works on a standard board
(To Do, In Progress, Done) and will suggest extra statuses that make the board clearer. With GitHub
Issues, every task is an issue, and you choose how its stage and priority are shown:

- **Labels** on the issue. Nothing else to set up.
- **A project board**, with a column for each stage and the priority on each card. Setup can
  create one, or use a GitHub Project you already have. It needs one more permission on your
  GitHub sign-in, and setup gives you the step to allow it.

You can change your mind later. Run `/buildhand:setup` again and it goes through every choice with your current
answer filled in: where tasks are kept, labels or a board, which board, how stages and priorities match, the task
marker (with Jira), how the project is run and tested, the base branch, how changes are merged, how they reach
people, and the description of your project. Your open tasks follow, with the same stage and priority.

### Moving to another tracker

Setup can move your tasks from GitHub Issues to Jira, from Jira to GitHub Issues, or from one Jira
project to another. It first shows what will move and where, and waits for your yes.

- Every open task moves, with its title, description, stage, priority and the tasks it waits on. A bug stays
  a bug, and is marked the way the new tracker marks bugs. A parent and its open parts stay together.
- Finished and dropped tasks stay where they are, unchanged. Their history stays only in the old tracker, so
  it goes if you shut that tracker down.
- Each task gets a new ticket with a new key and a link to the original. The original is closed with a
  link to the new ticket. Comments stay on the original; those not yet reflected in the task's
  description are added to it.
- Work in progress carries on from the new ticket, with the same pull request.
- Before Jira tasks are copied to a public repository, setup lists them, says that anyone will be able
  to read them, and goes ahead only if you say yes.
- If a move stops part-way, run setup again and it finishes. Until then you cannot file or continue a
  task.

It cannot move tasks to another GitHub repository.

`/buildhand:setup` checks each of these and gives you step-by-step instructions for
anything missing.

## On a public repository

Anyone can open issues and comment on a public repository. buildhand acts only on what you and your
collaborators write: the people you have given write access. Everyone else is a stranger, including
automated accounts.

- Strangers' comments are ignored, and continue tells you how many there were, with a link.
- A stranger's issue is never a task, even with buildhand's label. Point `/buildhand:continue` at it,
  and buildhand offers to file what it describes as a new task of your own, and shows you the draft first.
- buildhand never builds on, tries out or merges a stranger's pull request, or one from
  a fork: someone's separate copy of the repository, which people without write access to yours can
  change.
- In a debate, cofounder ignores what strangers wrote and tells you how much it ignored. If you ask it
  to debate something a stranger wrote, it says so, and treats the text as a claim to challenge. In a
  repository you cannot write to, it goes by who GitHub shows as the owner, a member or a
  collaborator, and tells you that this check is weaker.

This is checked on GitHub only. In Jira, buildhand trusts everyone who can write in the project.

## Install

```
claude plugin marketplace add mariastellini/buildhand
claude plugin install buildhand@buildhand
```

Then, inside the repository you want to work in:

```
/buildhand:setup
```

## Updates

You keep the version you installed until a new one is released and you update:

```
claude plugin update buildhand@buildhand
```

Then restart Claude Code. To get new versions without asking, run `/plugin` in Claude Code, choose
buildhand under **Marketplaces**, and turn on auto-update. [CHANGELOG.md](CHANGELOG.md) lists what
changed in each version. A first install can also include changes that are merged but not yet in a
numbered version.

## What setup adds to your repository

| File | Purpose |
|---|---|
| `CLAUDE.md` | A short index that every session reads first |
| `docs/buildhand.md` | This repository's settings: the tracker, how stages are shown, how to run, test and release |
| `docs/project-description.md` | What your project is, once you have confirmed it |
| `docs/wordbook.md` | The words your project uses, so they mean one thing everywhere |
| `docs/decisions/` | One dated file per decision, so later work respects it |

## What buildhand will not do

- Merge without your explicit acceptance, or while a check is failing. For a release's own change, such as a new
  version number, your yes to the release takes the place of the acceptance. Its checks must still pass.
- Release anything without your yes, by itself, or while the project's checks are failing. It releases all
  accepted changes or none, and does not undo a release.
- Change or undo a setting in an outside tool for a task without your yes to that one change, or enter a
  password, key or token for you.
- Create a repository, or change your Jira project, during setup. Those steps stay with
  you. The only things setup adds to your GitHub account are its labels, issues for tasks you move
  there and, if you choose a project board, either a new board or the columns, priorities and view your
  own board lacks, with cards for your tasks. It adds them after you say yes.
- Change a task or a board when you change your setup, before you say yes. Then it updates only
  its own tasks. When tasks move, it closes their originals with a link. Otherwise it changes only open
  ones: it writes their stage and priority on them, shows them the new way, and
  takes off only what it put there (its labels, the priority it wrote, its old marker in Jira and
  an old mark of a bug). It also marks open bugs as bugs, after a yes.
  If you leave a board behind, it asks whether to take its own cards off, finished tasks'
  included. It never removes other cards or the board. The exception is the blocked mark, which
  buildhand corrects on its own tasks without asking, in setup too.
- Change your automated test workflow without a yes, when you change the test command or the base
  branch.
- Pick up a ticket that does not carry the buildhand marker.
- Ask you to judge code.

## Status

Version 0.3.0. GitHub Issues and Jira are the supported trackers. Hosted
previews and other trackers are not included yet.

buildhand is early, and made of written instructions that Claude follows. Its automated tests check
that the instructions fit together, not that they work when followed. What to know before relying on it:

- buildhand is built with buildhand, on GitHub Issues with a project board. Do not assume that every
  other combination, Jira in particular, has been tried from start to finish.
- Keeping a split task as the parent of its parts is new, and has not been tried with a real Jira project.
- Flagging blocked tasks in Jira follows how Jira describes its flag, and has not been tried on a real
  project.
- The project description is new, and has not been tried yet in a real project.
- Tasks that change settings in an outside tool are new, and have not been tried yet with any tool.
- Releasing with buildhand is new, and has not been tried yet in a real project.
- Moving tasks to another tracker is new, and has not been tried with a real Jira project.
- In a repository you cannot write to, cofounder cannot see who has write access. It relies on
  GitHub's own note of who is a member, which is a weaker check. Someone who keeps their membership of
  an organisation private counts as a stranger there.
- Ignoring strangers on a public repository has not been tried with a real stranger's account.

## Problems, ideas and security

Anyone can report a problem or suggest an idea by opening an issue. Only collaborators can open pull
requests. [CONTRIBUTING.md](CONTRIBUTING.md) says how it works. Report a security problem privately,
as [SECURITY.md](SECURITY.md) describes.

## Licence

MIT. See [LICENSE](LICENSE).
