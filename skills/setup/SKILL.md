---
name: setup
description: Prepare a repository and its task tracker (GitHub Issues or Jira) for buildhand - check what is in place, create the local files, and guide the person through anything only they can do. Use when someone says "set up buildhand", "get started with buildhand", "check my buildhand setup", or when another buildhand skill reports that docs/buildhand.md is missing. Safe to run again at any time.
---

# Setup

Get a repository ready for buildhand, and leave the person with a clear checklist of what
is done and what remains. Setup can be run any number of times: it checks everything
again and changes only what is missing.

Read [`../../reference/rules.md`](../../reference/rules.md) first, for how to speak to the
person and what the stages are.

## What setup may and may not do

| Setup does itself | Setup only guides |
|---|---|
| Create a local git repository | Install software on the person's computer |
| Write the starter files in the repository | Create a repository on GitHub |
| Write a first automated test workflow | Connect the Atlassian connector |
| Add `.buildhand/` to `.gitignore` | Create or change anything in Jira |
| Create buildhand's labels in the GitHub repository, on a yes (GitHub Issues only) | |

Never install software for the person, never create a repository or change anything in
Jira for them. Give exact steps, wait, then check again. The one thing setup creates in
their GitHub account is the set of buildhand labels, and only after they say yes.

Before writing any file, say what you are about to write and wait for a yes. One yes can
cover all the starter files together.

## 1. Check everything, then show the checklist

Run every check before asking for anything, so the person sees the whole picture once.

| # | Check | How |
|---|---|---|
| 1 | git is installed and this folder is a repository | `git rev-parse --is-inside-work-tree` |
| 2 | The GitHub command-line tool is installed and signed in | `gh auth status` |
| 3 | The repository exists on GitHub | `gh repo view` |
| 4 | A tracker is chosen and reachable | see step 4 below |
| 5 | The tracker is ready for buildhand | Jira: project readable and mapped. GitHub: issues on, labels present |
| 6 | Changes are tested automatically | a workflow file under `.github/workflows/` runs the tests |
| 7 | The project can be run and tested | run and test commands are known |
| 8 | The starter files exist | `CLAUDE.md`, `docs/buildhand.md`, `docs/wordbook.md`, `docs/decisions/` |

Show the result as a short list with a plain mark for each: done, missing, or needs you.
Then work through what is not done, top to bottom.

## 2. Fix what is missing

**1. git.** If git is missing, give the install steps for their system and wait. If the
folder is not a repository, offer to create one (`git init`) and do it on a yes.

**2. The GitHub tool.** If `gh` is missing, give the install steps for their system. If it
is not signed in, ask them to run `gh auth login` themselves and follow its prompts. Never
handle their password or token.

**3. The GitHub repository.** If there is none, explain in two sentences what it is for,
then give the steps to create one on github.com (name, private or public, no starter
files) and the two commands that connect this folder to it. Wait, then check again.

**4. The tracker.** If `docs/buildhand.md` already names a tracker, use it. Otherwise ask
where the person wants their tasks to live, and recommend one:

| Tracker | Recommend it when |
|---|---|
| GitHub Issues | They have no tracker yet, work alone or in a small group, or the project is open source. Nothing else to connect. |
| Jira | Their team already plans its work in Jira. |

- **GitHub Issues** needs only checks 2 and 3. Confirm issues are switched on for the
  repository (`gh repo view --json hasIssuesEnabled`); if not, give the steps to switch
  them on in the repository's settings.
- **Jira** needs the Atlassian connector. If no Jira tool is available in this session,
  tell the person to add the Atlassian connector in Claude Code's connector settings and
  sign in, then start a new session and run `/buildhand:setup` again. Stop here; the
  remaining Jira steps need it.

**5a. GitHub Issues: the labels.** buildhand needs eleven labels in the repository: the
marker `buildhand`, six stage labels and four priority labels, as listed in
[`../../reference/tracker-github.md`](../../reference/tracker-github.md). List the ones
that are missing, explain in one sentence that labels are how the issue list shows each
task's stage and priority, and create them with `gh label create` on a yes. There is no
stage map to agree: every stage has its own label.

**5b. Jira: the project.** Ask for the project's key (the letters before the number in a
ticket, such as `SHOP` in `SHOP-12`), or offer a list of the projects they can see. Read
the project's statuses, work types and priorities. Then settle three things:

- **The stage map.** Follow [Mapping stages to statuses](#mapping-stages-to-statuses).
- **The task marker.** The default is the label `buildhand`, which needs no admin rights.
  If the project already has a work type that is clearly meant for this kind of work, or
  the person wants a dedicated one and can create it, offer that and explain the trade:
  a work type gives cleaner board filters, a label works for everyone today.
- **The priority map.** Match Urgent, Next, Soon and Someday to the project's own
  priorities, highest to lowest. Show the match and let them change it.

**6. Automated tests.** If no workflow runs the tests, offer to write one. Adapt
[`starter/test-workflow.yml`](starter/test-workflow.yml) to the project's language and its
test command, and explain in one sentence what it does: every proposed change is tested
before it can be accepted. If the project has no tests at all, say so plainly and write the
workflow anyway with the test command the project will use; the first task built will add
the first tests.

**7. Run and test commands.** Work them out from the project (its package file, its
README, its build files). Try each one. Show what you found and ask the person to confirm,
or to tell you how they normally start it. If the project is empty, record them as "not
yet decided" and say the first task will set them.

**8. Starter files.** Write any that are missing, from the files in
[`starter/`](starter/), filling in what you learned above. Never overwrite a file that
exists: for an existing `CLAUDE.md`, add the buildhand section from
[`starter/project-index.md`](starter/project-index.md) at the end if it is not there. Also add
`.buildhand/` to `.gitignore`.

| Starter file | Written to |
|---|---|
| [`starter/project-index.md`](starter/project-index.md) | `CLAUDE.md` |
| [`starter/buildhand.md`](starter/buildhand.md) | `docs/buildhand.md` |
| [`starter/wordbook.md`](starter/wordbook.md) | `docs/wordbook.md` |
| [`starter/decisions-README.md`](starter/decisions-README.md) | `docs/decisions/README.md` |
| [`starter/first-decision.md`](starter/first-decision.md) | `docs/decisions/<today>-work-is-carried-by-buildhand.md` |

For the wordbook, ask the person for the three to five words that matter most in their
project and what each means, and write those as the first entries.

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

## 3. Finish

1. Show the checklist again with its final marks.
2. If files were written, offer to commit them on a branch and open a pull request, or to
   leave them for the person to review first. Do not commit without a yes.
3. Say what is still theirs to do, if anything, as a numbered list.
4. When everything is done, tell them the two commands they will use:
   `/buildhand:capture` to file an idea, and `/buildhand:continue <key>` to work on one.

## Running setup again

On a repository that is already set up, setup checks the same eight things and reports.
With Jira it re-reads the project: if statuses were added since last time, it proposes a
finer stage map and updates `docs/buildhand.md` on a yes. With GitHub Issues it checks the
labels again and offers to create any that are missing. It never rewrites the wordbook or the
decisions.
