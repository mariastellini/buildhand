# The Brief

The Brief is the one document the person approves. It says what will be built, what will
not, and how they will know it works. It is written onto the ticket as `## Brief`.

It has two layers. The person reads and approves the first. You write the second for
whoever builds, and the person is told it exists but is not asked to approve it.

## Writing rules

- Write the product layer in the person's own words and the wordbook's terms. No jargon, no
  file paths, no code.
- Every sentence describes something a person could see or do. "The list shows the newest
  order first", not "sort by created date descending".
- Write it from what was settled in Briefing. Do not ask new questions while writing; if
  something is still open, go back to Briefing.
- Keep it short. A Brief that needs more than a page usually describes more than one task.

## Layout

```markdown
## Brief

### What is wrong or missing
What someone cannot do today, or what goes wrong, and who it happens to.

### Why it happens
For a bug only. The cause, in plain words. If it was not confirmed, start with "The cause is
unconfirmed." and then give the best guess.

### What will be different
What that person will be able to do, or will see, once this is built. Plain statements,
one per line.

### Outside changes
Only for a task that changes settings in an outside tool, and no file. A numbered list of every
change: which setting of which tool, and what it will become. One line each, in plain words.

### Project description
Only if the finished task makes the project description untrue. The new wording of each part that changes, in
full.

### Left out on purpose
What this task does not do, so nobody expects it. If the cause is unconfirmed, say here that the problem
may still happen if the guess is wrong, and that the checks below cannot show that it is gone.

### How we will know it works
A short numbered list of things to try. Each one says what to do and what should happen.
These become the checks at Acceptance, so each must be something a person can try.

---

### Builder's notes
(Written by buildhand. Not part of what the person approves.)

- **Approach:** how the change will be made, in a few lines.
- **Tests:** which behaviours get an automated test.
- **Cause:** for a bug, or an idea that describes something broken, the technical cause and how to
  make it happen, or what was tried and that the cause is a guess.
- **Old description:** the wording now, word for word, of each part under "Project description". Also for
  outside changes.
- **Words to add:** new wordbook entries, each with its meaning.
- **Decisions to record:** each as a title and one sentence.
```

Leave out any builder's note that has nothing to say. Leave out "Why it happens" for an idea, and never
for a bug: the cause is part of what the person approves. Leave out "Outside changes" for every task that
changes files: that section decides [how the task is carried](../skills/continue/outside-changes.md). Leave out
"Project description" if it stays true, or if there is none.

## The Brief for a parent

When a split task is kept as the parent of its parts, its Brief covers only the whole. Each part gets a full
Brief of its own later. Keep it short, without builder's notes:

```markdown
## Brief

### The goal
What people will be able to do once every part is finished.

### Why it happens
For a bug only. The cause in a sentence or two, as above.

### Left out on purpose
What none of the parts will do.

### The parts
The title of each part and one line about it, in the order they are needed.

### How we will know the whole works
A short numbered list of things to try once every part is finished. buildhand repeats them when the parent
closes, as a reminder.
```

## A good check

| Weak | Strong |
|---|---|
| "Export works" | "Click Export on the orders page. A file downloads with one row per order shown." |
| "Errors are handled" | "Enter a date in the past and press Save. A message says the date must be in the future, and nothing is saved." |
