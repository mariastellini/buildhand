# Setup's files

A build starts from the merged version of the project on GitHub, never from the files in the person's own
folder. So the files that setup writes have to be merged before anything can be built. This file says how to
see whether they are, how to offer to merge them, and how to do it on one yes.

Two places use it: the end of [setup](../skills/setup/SKILL.md#3-finish), and [the start of
Building](../skills/continue/stages/building.md#1-enter). Filing and briefing tasks never wait for it.

In the commands, `<root>` is the person's folder, as `git rev-parse --show-toplevel` prints it there, `<base>` is the base branch in `docs/buildhand.md`, and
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

**If all of them are merged,** they may have been merged another way, or a session may have stopped straight after
merging them. If one is on the base branch but not in the folder's last commit (`git -C "<root>" cat-file -e
"HEAD:<path>"` fails), [bring the person's folder up to date](#bring-the-persons-folder-up-to-date). If an
[earlier attempt](#look-for-an-earlier-attempt) left anything, [tidy up](#tidy-up). Neither needs a yes, and neither
holds up a build.

## Make the offer

**Make no offer if it could not be carried out,** and say what is missing instead: there is no repository on
GitHub yet, this folder is not connected to it, `docs/buildhand.md` has a section `## Unfinished switch` or a
row Board setup, or setup has not yet written all its starter files (a project description that was skipped does not
count). Say too that nothing can be built until setup's files are merged.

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
  builds will not have it. Look with the first of these and, if the folder has commits, the second:

  ```bash
  git -C "<root>" status --short --untracked-files=all
  git -C "<root>" log --oneline HEAD --not --remotes=origin
  ```

- in a brand-new project whose folder already has commits, that the first version on GitHub starts apart from
  them, and that the two have to be brought together later. Putting their own work on GitHub first avoids that.

End with the two choices that the place you came from names. **One yes covers everything up to merged:** ask
nothing more on the way, unless something below says so. Without a yes, commit nothing and send nothing.

## Merge them

**Never switch the branch of the person's folder, and never stage or commit anything in it.** Prepare the files in
`<root>/.buildhand/work/<name>`, called `<copy>` below. `<name>` is `buildhand-setup-files`, for the folder and for the
branch. Where this file says to use another name, add a number that no branch, here or on GitHub, and no folder in
`.buildhand/work/` has.

If git says that it does not know who is committing, ask for the name and email to show, and set them for this
repository only, with `git -C "<root>" config user.name` and `user.email`. **Never skip a hook.** If one stops a
commit, go to [If they cannot be merged](#if-they-cannot-be-merged).

### Look for an earlier attempt

Look for a branch or a folder with that name, or with that name and a number, here and on GitHub. If there is none,
go on with the next section.

- **A folder that `git -C "<root>" worktree list` does not show** is a leftover of a first version. Remove it only if
  this lists setup's files and nothing else. Otherwise leave it, and use another name:

  ```bash
  find "<copy>" -type f -not -path "<copy>/.git/*"
  ```

- **A branch:** carry on with it only if all of these are true. Otherwise leave it, and use another name.
  - It may be used, as [Branches](github-authors.md#branches) says.
  - Its pull request is open, or it has none.
  - Once its working copy is there (made again from the branch if it is missing) and the base branch is merged into it,
    it passes [Nothing else goes along](#nothing-else-goes-along).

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

### Nothing else goes along

Do this before sending the branch, and again before merging it. The first command shows everything the merge would
change, the second every commit that goes along:

```bash
git -C "<copy>" diff "origin/<base>...HEAD"
git -C "<copy>" log -p "origin/<base>..HEAD"
```

**The first may show only setup's files and additions, and the second no password, key or token.** If either shows
anything else, do not send or merge this branch. Start again under another name. If a password, key or token is
already on GitHub, say so: it has to be replaced.

### In a project with a base branch

1. **Make the working copy,** unless you carry on with an earlier one:

   ```bash
   git -C "<root>" worktree add --no-track -b "<name>" "<copy>" "origin/<base>"
   ```

2. **Make sure that it is a working copy of its own.** This has to print `<copy>`. If it prints anything else, stop: a
   commit there would land in the person's folder.

   ```bash
   git -C "<copy>" rev-parse --show-toplevel
   ```

3. **Put the files in,** as [What goes in](#what-goes-in) says, and commit them, naming each path. In an earlier
   attempt there can be nothing new to commit: then go on.

   ```bash
   git -C "<copy>" add -f -- <paths>
   git -C "<copy>" commit -m "Set up buildhand"
   ```

4. **Check that [nothing else goes along](#nothing-else-goes-along). Then send it,** and open a pull request against the
   base branch, unless there is one:

   ```bash
   git -C "<copy>" push origin "<name>"
   ```

   Use `gh pr create` with `--repo`, `--base`, `--head`, the title `Set up buildhand` and a body that lists the
   files in plain words. It belongs to no task, so name none.
5. **Wait for the automated checks,** up to fifteen minutes, with `gh pr checks <number> --repo <owner/name>`.
   Straight after the push it can say that there are none, because they have not started.
   - **All of them passed or were skipped:** go on.
   - **None appear within two minutes:** see [whether any should](#when-no-check-appears).
   - **One failed, or they are still running after fifteen minutes:** do not merge. Go to
     [If they cannot be merged](#if-they-cannot-be-merged).
6. **Check again that [nothing else goes along](#nothing-else-goes-along). Then merge that pull request,** with the merge
   method in `docs/buildhand.md` (`--squash`, `--merge` or `--rebase`), and only the commit whose checks you saw:

   ```
   gh pr merge <number> --repo <owner/name> --squash --match-head-commit <full id of the commit you sent>
   ```

   Never add `--admin`, `--auto` or `--delete-branch`.
7. **Check that it worked:** do [Are they merged?](#are-they-merged) again. Only if nothing is left are they merged.
8. [Bring the person's folder up to date](#bring-the-persons-folder-up-to-date), then [tidy up](#tidy-up).

### When no check appears

A check should appear only if one of these is true:

- **The base branch requires one.** Either of these prints its name:

  ```
  gh api "repos/<owner/name>/rules/branches/<base>" --jq '.[] | select(.type == "required_status_checks") | .parameters.required_status_checks[].context'
  gh api "repos/<owner/name>/branches/<base>" --jq '.protection.required_status_checks.contexts[]?'
  ```

- **A workflow in `<copy>/.github/workflows/` applies to this pull request:** it runs on pull requests, its branches
  include `<base>`, its paths include a file in this change, and GitHub Actions is switched on for the repository. One
  that runs only on a push does not apply.

**If neither is true, the project has no automated checks for this:** say so, and go on with the merge. If one is,
its check did not run, which is not a pass. Do not merge, and go to
[If they cannot be merged](#if-they-cannot-be-merged).

### In a brand-new project

There is nothing to open a pull request against, so the files become the first version directly. No automated check
runs before that.

1. **Make `<copy>` a small repository of its own,** with the person's name, email and hooks. `<hooks>`, `<user>` and
   `<email>` are what the first three commands print:

   ```bash
   git -C "<root>" rev-parse --path-format=absolute --git-path hooks
   git -C "<root>" config user.name
   git -C "<root>" config user.email
   git init -q "<copy>"
   git -C "<copy>" symbolic-ref HEAD "refs/heads/<base>"
   git -C "<copy>" config core.hooksPath "<hooks>"
   git -C "<copy>" config user.name "<user>"
   git -C "<copy>" config user.email "<email>"
   ```

2. **Put the files in,** as [What goes in](#what-goes-in) says, and commit them. `git -C "<copy>" rev-parse
   --show-toplevel` has to print `<copy>` first, and the last command may list only setup's files:

   ```bash
   git -C "<copy>" add -f -- <paths>
   git -C "<copy>" commit -q -m "Set up buildhand"
   git -C "<copy>" ls-tree -r --name-only HEAD
   ```

3. **Send it as the base branch.** `<address>` is what `git -C "<root>" remote get-url --push origin` prints:

   ```bash
   git -C "<copy>" push "<address>" "HEAD:refs/heads/<base>"
   ```

   **Never force it.** If GitHub refuses because something is there now, the project is no longer brand-new.
   [Tidy up](#tidy-up), start again at [Are they merged?](#are-they-merged), and make the offer again, because it now
   goes another way.
4. **Check that it worked:** do [Are they merged?](#are-they-merged) again. Only if nothing is left are they merged.
5. [Bring the person's folder up to date](#bring-the-persons-folder-up-to-date), then [tidy up](#tidy-up).

### Tidy up

Remove only what buildhand made here, each item only if it is there. If a command is refused, leave that item and say so.

- **The folder of a first version,** which `git -C "<root>" worktree list` does not show: remove it as [Look for an
  earlier attempt](#look-for-an-earlier-attempt) says, and only then.
- **The working copy and the branch,** only once its pull request is merged. GitHub may have deleted its branch already:

  ```bash
  git -C "<root>" worktree remove "<copy>"
  git -C "<root>" branch -D "<name>"
  git -C "<root>" push origin --delete "<name>"
  ```

- **If its pull request is still open** although the files were merged another way, leave it all, and say that the pull
  request is no longer needed and can be closed.

## Bring the person's folder up to date

The folder still holds its own copies of the merged files, which would block a later update. These steps make git
see them as the merged ones. **They change no text in any of setup's files and none of the person's work.** If a
condition is not met or a command is refused, stop here and never force it: say that the folder is not up to date
with GitHub and why. Builds do not need it, so go on with what comes next.

1. **Find the commit that brought the files in,** called `<merged>` below. `<paths>` are the setup's files that were
   merged. If only `CLAUDE.md` or `.gitignore` was, leave out `--diff-filter=A`:

   ```bash
   git -C "<root>" log -1 --first-parent --diff-filter=A --format=%H "origin/<base>" -- <paths>
   ```

2. **Get the folder ready for it.**
   - **The folder has commits:** only if it is on `<base>`. This brings in what was merged earlier, and git refuses if
     that would overwrite anything. The last command may list only setup's files:

     ```bash
     git -C "<root>" merge --ff-only "<merged>^"
     git -C "<root>" merge-base --is-ancestor HEAD "<merged>"
     git -C "<root>" diff --name-only HEAD "<merged>"
     ```

   - **The folder has no commits,** so `git -C "<root>" rev-parse --verify -q HEAD` prints nothing: the first command
     may list only setup's files. Run the second only then:

     ```bash
     git -C "<root>" ls-tree -r --name-only "<merged>"
     git -C "<root>" symbolic-ref HEAD "refs/heads/<base>"
     ```

3. **Let the branch follow, for those files only.** Then bring in what was merged later:

   ```bash
   git -C "<root>" reset -q --soft "<merged>"
   git -C "<root>" reset -q -- <paths>
   git -C "<root>" merge --ff-only "origin/<base>"
   ```

If a brand-new project's folder had commits of its own, its history and the one on GitHub have to be brought together
later: say so.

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
- **A check did not run:** say which, and what usually holds it up, such as an approval that GitHub asks for on the pull
  request's page. Once the person has seen to it, wait for the checks again. If a check is required but nothing in
  the project runs it, say that someone who manages the repository has to change that rule.
- **A hook stopped the commit:** say what it reported. Correct what is wrong in a file that setup wrote, in the person's
  folder too, and commit again. If the cause is elsewhere, say what has to be fixed first.
- **GitHub does not allow the merge:** say what it asks for, such as an approval by someone else. If only the merge
  method is not allowed, say which ones are, and use the one they choose. Write it in `docs/buildhand.md` in both
  places, and wait for the checks again.
- **GitHub refuses the workflow file** because the sign-in lacks the `workflow` permission: ask the person to run
  `gh auth refresh -s workflow` themselves, then send it again.
- **They cannot write to the repository:** say that someone who can has to do this.
