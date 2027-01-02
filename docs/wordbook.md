# Wordbook

The words this project uses, and what each one means here. When a word is in this book,
use it the same way in tasks, Briefs, code and conversation.

Add a word when people use it to mean different things, or when the project needs a word
it does not have. Keep entries short. buildhand proposes new entries during Briefing.

## How to write an entry

| Column | What goes in it |
|---|---|
| Word | The term, as people should write it |
| Means | One or two sentences. What it is, in this project |
| Not to be confused with | Nearby words that mean something else here, or words people wrongly use for it |

## Words

| Word | Means | Not to be confused with |
|---|---|---|
| Task | One bug or idea, filed on the tracker with a priority, that buildhand carries from Captured to Done or Dropped. It is always in exactly one stage. A task that is split can become the parent of its parts. | Ticket: the tracker's record that holds a task. Issue: what GitHub calls that record. |
| Bug | A task about something that does not work as it should. On the tracker it carries a mark that shows it is one. | Finding: something wrong that buildhand notices in a change before it is accepted. Blocker: something only the person can resolve. |
| Idea | A task about something new or different that someone wants. A task that does not say what it is counts as an idea. | Bug: something that exists does not work as it should. |
| Project description | The short, confirmed statement of what the project is and who it is for, how people get it and use it, and what it is deliberately not. Every task is held against it, and a task that changes it has the new wording in its Brief. | The text of a ticket. A roadmap: the description holds facts, not plans. |
| Stage | Where a task is in its life. There are eight: Captured, Briefing, Ready to build, Building, Checking, Ready to accept, Done and Dropped. The stage written on the ticket is the truth. | Status, label or column: how a tracker displays a stage, which may be less exact. |
| Brief | The written agreement of what will be built and what will not, which the person approves before anything is built. A parent's Brief covers only the whole: its goal, what is left out, its parts and how to know it works. | Briefing: the stage in which the questions are asked and the Brief is written. Briefing notes: the running list of what is settled and still open. |
| Gate | A point where buildhand stops and waits for the person's decision. There are only two: the Brief gate and the Acceptance gate. | Blocker: something only the person can resolve, which stops work at any point. |
| Dependency | One task cannot be built until another task or ticket is finished. It is recorded as a link between the two. | Priority: how soon a task is wanted. A dependency never changes it. |
| Blocked task | A task waiting for at least one unfinished task or ticket. It can be briefed but not built. | Blocker: something only the person can resolve. |
| Blocked mark | What the tracker shows on a blocked task: a "blocked" label on GitHub, and the flag in Jira. It displays the links and is not their source. | Dependency: the link that makes a task blocked. Task marker: the label or work type that shows a ticket belongs to buildhand. |
| Ready task | An open task that is not blocked, whatever its stage. | Ready to build: the stage in which the Brief is approved and nothing is built. |
| Part | A task made by splitting a bigger one. It has its own Brief and its own acceptance. | Sub-issue: how GitHub shows a part. Someone can attach an issue that is not one. |
| Parent | A split task kept open to hold the plan for its parts. It closes by itself when no part is open. In Jira it is shown as an Epic where possible. | Epic: Jira's work type, which people also use for other things. A task that others wait for: that is a dependency. |
| Outside change | A change to the settings of a tool outside the repository, live as soon as it is made. buildhand asks for a yes before each one, except in a release, where one yes covers all the steps that were shown. | Change, or pull request: a change to the project's files, which takes effect only once it is merged, and may then still wait for a release. What setup changes: buildhand's own columns, labels and settings. |
| Tracker | The place where tasks are kept: GitHub Issues or Jira. The ticket on the tracker holds everything about a task. | Board: a display of the tracker's tasks. Task marker: the label that shows a ticket belongs to buildhand. |
| Board | A GitHub Project that shows a repository's tasks as cards, with a column for a stage. It displays the tracker; it is not a tracker itself, and changing a card by hand does not change the task. | Tracker: where the tasks are kept. In Jira, board keeps its usual Jira meaning. |
| Move | Taking a project's open tasks to another tracker or Jira project, where each gets a new ticket. Finished and dropped tasks stay. | Changing a task's stage, which the tracker's Move operation shows on the ticket. Switch: changing how tasks are shown or found in the same place, or changing the tracker without taking the old tasks along. |
| Original | The ticket a moved task had before, closed with a link to the new one. It is no longer a task. | Ticket: any record on the tracker. The task itself carries on from its new ticket. |
| Collaborator | Someone the owner has given write access to the repository. On GitHub, buildhand acts only on what the owner and collaborators write. Where the person cannot write to the repository, GitHub does not say who has that access, so in a debate the cofounder goes by who GitHub shows as the owner, a member or a collaborator. | Contributor: someone whose change was merged, who may have no write access. |
| Stranger | Anyone who is neither the owner nor a collaborator, including automated accounts. Strangers can open issues and comment, but buildhand does not act on what they write. In a debate about a repository the person cannot write to, it is anyone but the person whom GitHub does not show as the owner, a member or a collaborator. | Collaborator: has write access. Someone who lost that access is a stranger again. |
| Release | Getting everything accepted since the last time to the people who use the project, on the owner's yes. | Merge: adds an accepted change to the project, which may not reach anyone yet. Version: the numbered release of buildhand itself. |
| Live | The people who use the project have it. | Merged: part of the project, but perhaps not released yet. |
| Version | A numbered release of buildhand that people who installed it receive. Released only when the owner says so. | The base branch: where accepted changes are merged, which may hold changes not in any version yet. |
| Cofounder | The buildhand skill that debates a direction with the owner until they commit to a decision, before any task exists. | Briefing: the stage that asks questions about a task already filed. |
