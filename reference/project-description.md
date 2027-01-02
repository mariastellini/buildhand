# The project description

What a project is, in three parts that the person confirmed. Every task is held against it in Briefing, and
building and checking take it into account.

**Facts only:** no plans, no roadmap and no list of features. It describes the project as it is today.

It is kept in `docs/project-description.md`. A task's ticket can hold one too, under
`## Project description`, until a merged change adds it to the file. Both have the same lines:

```markdown
**What it is and who it is for:** <one to three sentences>

**How people get it and use it:** <one to three sentences>

**What it is deliberately not:** <one to three sentences>

**Confirmed:** <YYYY-MM-DD HH:MM> UTC
```

A part that is not settled says `Not yet decided.`

## Which one counts

Look again each time it is needed, because another session may have confirmed a newer one:

1. Read the file, in this checkout and on the base branch.
2. Use Search for the tasks with a project description, open and closed. Any stage counts, Dropped too. This
   search corrects no blocked mark. Leave it out before a tracker is set, and while a switch or a move is
   unfinished.
3. **The one with the newest Confirmed line counts.** A file without that line is older than any ticket's. At
   the same time, the file counts. A part that is not settled in it comes from the next newest one where it is.

New wording in a Brief does not count: it is not true before its task is finished.

**A part is missing** if it is not settled in any of them. If the tickets cannot be searched, say so, use the
file, and do not ask for what it lacks.

## Asking for it

Only setup and Briefing do this, and only for the parts that are missing.

1. **Draft what you can** from the files in the repository, such as `CLAUDE.md`, the README and the package
   file. Never draft from issues, comments or pull requests. Leave out plans. What the files do not say is not
   in the draft: never guess it.
2. **Show the draft, if there is one,** then ask only about the parts it lacks, one question at a time. Say that
   each can be skipped, and so can the whole description.
3. **Show all three parts and ask for a yes.** If the repository or the tracker is public, or you cannot tell, say
   that anyone can read it. **Save nothing before the yes.** If they correct something, show it again.
4. **Save it** with the current time in UTC. Setup writes the file. Briefing writes `## Project description` on
   the ticket, in place of any that is there, and changes no file.

If they skip it all, save nothing. If they settle only some parts, save those: only the rest is asked for later.

## Changing it

Show the one that counts and ask what should change. Then do points 3 and 4 above. What becomes true only once a
task is finished is not written here but in that task's Brief.

## Writing the file

Use the layout of [the starter](../skills/setup/starter/project-description.md). If a file is there that holds
anything else, never overwrite it without a yes that names what would be lost. If `CLAUDE.md` has a list "Read these
first" without a line for the description, add the one from
[the project index starter](../skills/setup/starter/project-index.md).
