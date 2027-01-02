# Setup's files

A build starts from the merged version of the project on GitHub, never from the files in the person's own
folder. So the files that setup writes have to be merged before anything can be built. This file says how to
see whether they are, how to offer to merge them, and how to do it on one yes.

Two places use it: the end of [setup](../skills/setup/SKILL.md#3-finish), and [the start of
Building](../skills/continue/stages/building.md#1-enter). Filing and briefing tasks never wait for it.

In the commands, `<root>` is the person's folder, `<base>` is the base branch in `docs/buildhand.md`, and
`origin` is the remote that leads to the GitHub repository named there: use its real name if it has another.
Put the values in yourself. Do not keep them in shell variables.

## Which files these are

| In the repository | What to call it |
|---|---|
| `docs/buildhand.md` | buildhand's settings |
| `docs/project-description.md` | the project description |
| `docs/wordbook.md` | the wordbook |
| `docs/decisions/README.md`, and the file there whose name ends in `-work-is-carried-by-buildhand.md` | the record of decisions |
| The workflow setup wrote, under `.github/workflows/` | the automated tests |
| In `CLAUDE.md`, only the sections `## How work is done here` and `## Read these first` | the page every session reads first |
| In `.gitignore`, only the line `.buildhand/` | a line that keeps buildhand's working copies out of the project |

Nothing else is setup's. A file in this list that was there before setup ran is the person's own. In a later
session, go by whether it follows [setup's starter](../skills/setup/SKILL.md#2-fix-what-is-missing). A
workflow that setup wrote says `Written by buildhand's setup` at its top. If one without that line is not merged
and **Automated checks** in the settings names it, ask who wrote it.

What the person corrected in one of these files while reviewing it belongs to it.

## Are they merged?

Look at GitHub each time. Never go by what is committed in the person's folder: a commit that was not sent to
GitHub is not merged.

1. List the branches on GitHub:

   ```bash
   git -C "<root>" ls-remote --heads origin
   ```

   | The answer | What it means |
   |---|---|
   | The command fails | You cannot tell. Say so and why. Make no offer, and start no build |
   | It works and prints nothing | The project is **brand-new**: nothing is merged, so none of setup's files are |
   | It lists branches, but not `refs/heads/<base>` | The settings name a base branch that is not on GitHub. Say so, and that running `/buildhand:setup` again can change it. Make no offer, and start no build |
   | It lists `refs/heads/<base>` | Go on with 2 |

2. Fetch the base branch, and compare it with the person's folder:

   ```bash
   git -C "<root>" fetch origin "+refs/heads/<base>:refs/remotes/origin/<base>"
   ```

   - **A whole file** is not merged if it is in the folder and this fails:

     ```bash
     git -C "<root>" cat-file -e "origin/<base>:<path>"
     ```

   - **`CLAUDE.md`** is not merged if the one in the folder mentions `/buildhand:continue` and the one on the
     base branch does not, or is not there. Read that one with `git -C "<root>" show "origin/<base>:CLAUDE.md"`.
   - **`.gitignore`** is not merged if the one in the folder has the line `.buildhand/` and the one on the base
     branch does not, or is not there.

**Only what is missing there counts.** A file that is on the base branch with other text is merged: a later
change to it is not handled here. A file that is missing from the folder as well does not count either.

## Make the offer

**Make no offer if it could not be carried out,** and say what is missing instead: there is no repository on
GitHub yet, this folder is not connected to it, `docs/buildhand.md` has a section `## Unfinished switch` or a
row Board setup, or setup has not yet written all its starter files (a project description that was skipped does not count).
Say too that nothing can be built until setup's files are merged.

Read every file you are about to list. If one holds a password, a key or a token, make no offer: say which, and
that it has to come out first.

Then say, in plain words:

- which of setup's files are not merged, each by its name in the table above, without paths;
- that on a yes they become part of the project on GitHub, through a pull request that buildhand merges once the
  automated checks pass, or, in a brand-new project, directly as its first version;
- if the repository is public, or you cannot tell, that anyone can read them;
- if `git -C "<root>" check-ignore <paths>` names any of them, that the project is set not to share that file,
  and that a yes shares it;
- **if anything else in the folder is not on GitHub,** uncommitted or committed, that it stays as it is and that
  builds will not have it. Look with `git -C "<root>" status --short` and, if the folder has commits,
  `git -C "<root>" log --oneline HEAD --not --remotes=origin`;
- in a brand-new project whose folder already has commits, that the first version on GitHub starts apart from
  them, and that the two have to be brought together later. Putting their own work on GitHub first avoids that.

End with the two choices that the place you came from names. **One yes covers everything up to merged:** ask
nothing more on the way, unless something below says so. Without a yes, commit nothing and send nothing.

## Merge them

**Never switch the branch of the person's folder, and never stage or commit anything in it.** Prepare the files in
`<root>/.buildhand/work/setup-files`, called `<copy>` below.

If git says that it does not know who is committing, ask for the name and email to show, and set them for this
repository only, with `git -C "<root>" config user.name` and `user.email`. Never skip a hook.

### What goes in

Only what [is not merged](#are-they-merged):

- **A whole file:** copy it from the person's folder as it is now.
- **`CLAUDE.md`:** start from the one on the base branch. If there is none, start from an empty file. Add the two
  sections at the end, as they read in the person's folder. If that file holds nothing but what setup writes, copy it
  whole. If the one on the base branch already has the sections, but lacks the line for a project description that
  goes in now, add only that line.
- **`.gitignore`:** start from the one on the base branch, or from an empty file, and add the line `.buildhand/`.

Never copy `CLAUDE.md` or `.gitignore` whole when they hold anything of the person's: their own unfinished edits
would go along.

### In a project with a base branch

1. **Look for an earlier attempt.** If the branch `buildhand-setup-files` exists, or one with a number added to that
   name, here or on GitHub, check it as [Branches](github-authors.md#branches) says. If its pull request is still open and may be used, carry on with it:
   use its working copy, or make it again from that branch, and bring the base branch in. If the branch has no
   pull request yet, and only setup's files are in it, carry on with it in the same way. Otherwise add a number
   to the name that no branch and no folder in `.buildhand/work/` has, and use that name for both.
2. **Make the working copy,** if there is none:

   ```bash
   git -C "<root>" worktree add --no-track -b buildhand-setup-files "<copy>" "origin/<base>"
   ```

3. **Put the files in,** as [What goes in](#what-goes-in) says, and commit them, naming each path:

   ```bash
   git -C "<copy>" add -f -- <paths>
   git -C "<copy>" diff --cached
   git -C "<copy>" commit -m "Set up buildhand"
   ```

   Read what the second command shows before the third. If it holds anything that is not setup's, take it out. In an
   earlier attempt there can be nothing new to commit: then go on.
4. **Send it, and open a pull request** against the base branch, unless there is one:

   ```bash
   git -C "<copy>" push origin buildhand-setup-files
   ```

   Use `gh pr create` with `--repo`, `--base`, `--head`, the title `Set up buildhand` and a body that lists the
   files in plain words. It belongs to no task, so name none.
5. **Wait for the automated checks,** up to fifteen minutes, with `gh pr checks <number> --repo <owner/name>`.
   Straight after the push it can say that there are none, because they have not started.
   - **All of them passed or were skipped:** go on.
   - **None appear within two minutes:** look for a workflow in `<copy>/.github/workflows/` that runs on pull
     requests, and for checks on the base branch's last commit. If there is neither, the project has no automated
     checks: say so, and go on. If there is one, its checks did not run: that is not a pass. Do not merge, and go
     to [If they cannot be merged](#if-they-cannot-be-merged).
   - **One failed, or they are still running after fifteen minutes:** do not merge. Go to
     [If they cannot be merged](#if-they-cannot-be-merged).
6. **Merge that pull request,** with the merge method in `docs/buildhand.md` (`--squash`, `--merge` or
   `--rebase`), and only the commit whose checks you saw:

   ```
   gh pr merge <number> --repo <owner/name> --squash --match-head-commit <full id of the commit you sent>
   ```

   Never add `--admin`, `--auto` or `--delete-branch`.
7. **Check that it worked:** do [Are they merged?](#are-they-merged) again. Only if nothing is left are they merged.
8. [Bring the person's folder up to date](#bring-the-persons-folder-up-to-date). Then remove what you made here,
   and nothing else: the working copy with `git -C "<root>" worktree remove "<copy>"`, and the branch, here with
   `git -C "<root>" branch -D buildhand-setup-files` and on GitHub with
   `git -C "<root>" push origin --delete buildhand-setup-files`. GitHub may have deleted it already.

### In a brand-new project

There is nothing to open a pull request against, so the files become the first version directly. No automated check
runs before that.

1. **Put the files in `<copy>`,** a plain new folder, as [What goes in](#what-goes-in) says. If an earlier attempt
   left that folder there, empty it first. Nothing else may be in it.
2. **Make one commit of that folder,** without touching the person's own. `<git folder>` is what the first command
   prints, `<tree>` what the third prints, and `<commit>` what the fourth prints:

   ```bash
   git -C "<root>" rev-parse --absolute-git-dir
   GIT_INDEX_FILE="<copy>.index" git --git-dir="<git folder>" --work-tree="<copy>" add -f -A
   GIT_INDEX_FILE="<copy>.index" git --git-dir="<git folder>" write-tree
   git -C "<root>" commit-tree <tree> -m "Set up buildhand"
   ```

   Look at `git -C "<root>" ls-tree -r --name-only <commit>`. It has to list setup's files and nothing else.
3. **Send it as the base branch:**

   ```bash
   git -C "<root>" push origin "<commit>:refs/heads/<base>"
   ```

   **Never force it.** If GitHub refuses because something is there now, the project is no longer brand-new: start
   again at [Are they merged?](#are-they-merged), and make the offer again, because it now goes another way.
4. **Check that it worked:** do [Are they merged?](#are-they-merged) again.
5. [Bring the person's folder up to date](#bring-the-persons-folder-up-to-date). Then remove `<copy>` and
   `<copy>.index`, and nothing else.

## Bring the person's folder up to date

The folder still holds its own copies of the merged files, which would block a later update. These steps make git
see them as the merged ones. **They change no text in any of setup's files and none of the person's work.** If a
condition is not met or a command is refused, stop here and never force it: say that the folder is not up to date
with GitHub and why. Builds do not need it, so go on with what comes next.

**In a project that had a base branch:** only if the folder is on `<base>`. `<before>` is the commit the base branch
was at just before this merge.

1. Bring in what was merged earlier. git refuses if that would overwrite anything:

   ```bash
   git -C "<root>" merge --ff-only <before>
   ```

2. Go on only if this lists setup's files that were just merged, and nothing else:

   ```bash
   git -C "<root>" diff --name-only HEAD "origin/<base>"
   ```

   If the folder has commits that are not on GitHub, stop here. To see it:
   `git -C "<root>" merge-base --is-ancestor HEAD "origin/<base>"` fails.
3. Let the branch follow, for those files only:

   ```bash
   git -C "<root>" reset -q --soft "origin/<base>"
   git -C "<root>" reset -q -- <paths>
   ```

**In a project that was brand-new:** only if the folder has no commits, so that
`git -C "<root>" rev-parse --verify -q HEAD` prints nothing. With commits of its own, leave it, and say that its
history and the one on GitHub have to be brought together.

```bash
git -C "<root>" symbolic-ref HEAD "refs/heads/<base>"
git -C "<root>" reset -q --soft "origin/<base>"
git -C "<root>" reset -q -- <paths>
git -C "<root>" branch -q --set-upstream-to="origin/<base>"
```

Never use `reset --hard`, `checkout`, `clean` or `stash` in the person's folder.

## If they cannot be merged

Say in plain words what happened, with the link to the pull request if there is one, and that **nothing can be built
until the files are merged.** Leave the pull request, its branch and the working copy as they are: the next
offer carries on with them. Never go around a rule of the repository, and never merge with a failed check.

- **A check failed:** say which, and what it means. If the cause is in a file that setup wrote, such as a test
  command that does not work, offer to correct it. On a yes, correct it in the person's folder and in the working
  copy, send it, and wait for the checks again. If the cause is in the project itself, say that it has to be fixed
  there first.
- **The checks are still running:** ask whether to wait again.
- **GitHub does not allow the merge:** say what it asks for, such as an approval by someone else. If only the merge
  method is not allowed, say which ones are, and use the one they choose. Write it in `docs/buildhand.md` in both
  places, and wait for the checks again.
- **GitHub refuses the workflow file** because the sign-in lacks the `workflow` permission: ask the person to run
  `gh auth refresh -s workflow` themselves, then send it again.
- **They cannot write to the repository:** say that someone who can has to do this.
