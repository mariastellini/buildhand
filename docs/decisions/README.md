# Decisions

One file per decision that later work must respect. A decision belongs here when it would
be expensive to reverse, or when someone could reasonably have chosen otherwise and will
wonder why.

## Rules

- **One file each**, named `<YYYY-MM-DD>-<short-title>.md`, dated the day it was made.
- **Never edit a decision to change its meaning.** To change course, write a new decision
  and name the one it replaces. The old file stays, marked as replaced.
- **Plain words.** Someone new to the project should understand it without help.

## Format

```markdown
# <The decision, as one sentence>

- **Date:** <YYYY-MM-DD>
- **Standing:** in force | replaced by <file name>
- **Replaces:** <file name, or leave this line out>

## What we decided
Two or three sentences.

## Why
The reasons, and what made this the moment to decide.

## What we ruled out
Each alternative in a line, with why it lost.

## What follows from it
What this makes easier, what it makes harder, and anything people must now do differently.
```
