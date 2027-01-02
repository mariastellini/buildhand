# Setting up a project board

How setup prepares a GitHub Project to show each task's stage and priority. Follow this
only when the person chose the board in this run, or when `docs/buildhand.md` already says
`board`. Changing from labels to a board, from one board to another, or how a board is matched,
starts in [`change-choices.md`](change-choices.md), which sends you to the steps here.

A **board** here is a GitHub Project. The tasks themselves are always issues, and the stage
and priority written on the issue are the truth; the board only shows them. How cards are
added and moved is in
[`../../reference/tracker-github.md`](../../reference/tracker-github.md).

Three rules hold throughout:

- **Nothing is created or changed on GitHub before the person says yes** to a list of
  exactly what will be added. Everything before that yes only reads.
- **A recorded choice is changed only through [`change-choices.md`](change-choices.md),** which
  brings every open task along. Never replace labels with a board, a board with labels, or one
  board with another by only editing the settings.
- **Send each change once.** If a call fails, read what is there before trying again, so
  nothing is created twice.

Values in `<angle brackets>` are for you to fill in.

The path through this file: check the permission (step 1). If no board is recorded, ask
where it comes from (step 2), agree what to add (step 3 or 4), then make the changes
(step 6). If a board is recorded, go from step 1 to step 5.

**When [`change-choices.md`](change-choices.md) or [`move-tasks.md`](move-tasks.md) sent you here to
settle a board or a match,** steps 1 to 4 only settle what to do. Do not ask for the yes in step 3 or 4,
and do not go on to step 6: take the list back there, where one yes covers every change.

## 1. Check the permission

Changing a board needs the `project` permission on the `gh` sign-in. It is not there by
default, and `read:project` is not enough. Look at the "Token scopes" line of
`gh auth status` for the active account.

- **`project` is listed:** go on.
- **`project` is not listed:** tell the person that GitHub has not yet allowed buildhand to
  change boards, and ask them to run this themselves in a terminal and follow its prompts:

  ```
  gh auth refresh -h github.com -s project
  ```

  Never run it for them. Wait, then check again. Until the permission is there, create
  nothing: no board, no label. If they would rather not allow it:
  - with no board recorded, offer labels instead;
  - when agreeing a change to a board, offer to keep what they have;
  - when finishing a switch that stopped, follow "If the new choice cannot be used" in
    [`change-choices.md`](change-choices.md);
  - with a board recorded, finished or not, say that buildhand cannot move its cards until this is
    done. They can allow it, or change to labels in section 2 of
    [`change-choices.md`](change-choices.md), which works with the **Board setup** row still there.
- **The sign-in comes from a `GH_TOKEN` or `GITHUB_TOKEN` variable:** `gh auth refresh`
  cannot change it. Ask the person to give that token the `project` permission on GitHub,
  or to sign in with `gh auth login` instead. Then check again.
- **Not signed in:** no scopes are shown then either. Stop and go back to point 2 of section 2 in
  [`SKILL.md`](SKILL.md).
- **Signed in, but no scopes are shown:** go on. If GitHub later refuses a call for lack of permission,
  come back here.

## 2. Ask where the board comes from

Ask whether to create a new board or use one they already have. Recommend a new one unless
their team already follows a board.

- **A new board** belongs to whoever owns the repository. Go to step 3.
- **One they have:** take a link, or show them a list to choose from. A link names the owner
  and the number: `https://github.com/users/<owner>/projects/<number>` or
  `https://github.com/orgs/<owner>/projects/<number>`. To list boards, run this for the
  repository's owner, and again with `@me` if that is someone else:

  ```
  gh project list --owner <login> --limit 1000 --format json
  ```

  When changing from one board to another, leave out the board being left behind, and do not
  accept a link to it.

  Go to step 4.

## 3. Agree a new board

List the owner's boards as in step 2. If one already has the title you would use, show its number
and link, and ask whether to use that one (go to step 4) or to create another. Never offer the
board being left behind. **A new board's title must be one that none of the owner's boards has,**
the one being left behind included: if it is taken, add a number, such as
`<repository name> tasks 2`. That way a board can be told apart if setup stops just after creating
it.

Say what will be added, and wait for a yes:

- a private board named `<repository name> tasks`, or the title settled above, linked to the repository. If the
  repository is public, add that only people they invite can see the board until they make
  it public in its settings;
- eight columns, one for each stage: Captured, Briefing, Ready to build, Building, Checking, Ready to accept, Done, Dropped;
- a priority on each card: Urgent, Next, Soon, Someday;
- a board view named `Tasks`, which shows the cards in those columns;
- the label used as the task marker and the label `blocked`, if the repository lacks them;
- a card for each open task the repository already has, if any. Say how many;
- the board's details, in `docs/buildhand.md`.

On the yes, go to step 6. Each stage and each priority maps to the option of the same name.

## 4. Agree how to use a board they already have

1. **Read it** with [the board's details](#reading-the-boards-details). If it is not found,
   is closed, or `viewerCanUpdate` is false, say so and ask step 2's question again.

2. **Find the field that makes the columns.** Only ever use a single-select field whose
   `isIssueField` is false. One where it is true belongs to GitHub's issue fields, not to
   the board, and the instructions for cards do not work on it. Take the field that the
   first view with layout `BOARD_LAYOUT` uses for its columns, or `Status` if that one will
   not do. If neither will, this board cannot be used: ask step 2's question again.

3. **Match the stages to the columns,** by meaning, not by name. Every stage gets exactly
   one column, and several may share one. With only Todo, In Progress and Done:

   | Stage | Column |
   |---|---|
   | Captured | Todo |
   | Briefing, Ready to build, Building, Checking, Ready to accept | In Progress |
   | Done, Dropped | Done |

   Two limits hold, because GitHub can close an issue when its card reaches a finished
   column. Never match an open stage (the first six) to a column for finished or cancelled
   work, and never match Done or Dropped to a column for work that is still open. If the
   person asks for that, explain why not. If the board has no column for one of the two
   kinds, that column has to be added for the board to be used. If they decline it, ask step 2's
   question again.

4. **Match the priorities** to a field named `Priority`, or one clearly meant for it,
   highest to lowest. The same limit on `isIssueField` applies. Several priorities may share
   an option. If there is no field that will do, offer to add one.

5. **Look for a view that will do:** its layout is `BOARD_LAYOUT`, its columns are the field
   from point 2, it shows the priority field if there is one, and its `filter` is empty or
   clearly lets through every issue of this repository, open and closed. A filter such as
   `label:bug` or `-status:Done` hides buildhand's cards.

6. **Show both matches** and let the person change them.

7. **Offer to add what is missing:** the columns for stages that share one, the priorities
   that share an option, or the priority field, and a board view named `Tasks` if no view
   will do. Say what it gives them: the board shows at a glance which tasks are waiting for
   them. List each thing by name, and say that columns, views and cards already there stay
   as they are. They can take all of it, some of it or none.

   If they decline, the board still works:
   - Stages and priorities that share an option are told apart by what is written on the
     issue.
   - **With no priority field,** record the priority field as `none`, and `none` for each
     row of the priority map. The priority is then only on the issue.
   - With no view that will do, use the first view with layout `BOARD_LAYOUT` and say what
     its filter or fields hide. If there is no such view, use the board's own address.

8. **Get one yes** for the additions they took, plus these, which buildhand cannot work
   without: the label used as the task marker, if the repository lacks it; a card for each open
   task the repository already has, if any (say how many); and the board's details in
   `docs/buildhand.md`. Then go to step 6. Without a yes to these, change nothing and ask
   step 2's question again.

   Offer the label `blocked` in the same list, if it is missing: it shows which tasks wait for another.
   They can turn it down and still use the board.

## 5. Check a board that is already recorded

**If the settings have a section `## Unfinished switch`,** do not use this step: section 5 of
[`change-choices.md`](change-choices.md) finishes the switch.

**During the first checklist, only read.** Compare the board with the settings as below, mark the
check as done, missing or needs you, and go back to [`SKILL.md`](SKILL.md). Ask nothing and change
nothing: what is said below about asking comes after the choices.

Read [the board's details](#reading-the-boards-details).

- **The board is not found, or is closed:** say so. Tasks are safe: they are issues, and
  each carries its stage and priority. Go to section 2 of
  [`change-choices.md`](change-choices.md), where they choose another board, or labels. That works
  with the **Board setup** row still there.
- **`viewerCanUpdate` is false:** say that their GitHub account can no longer change this
  board: someone who manages the board has to let them, or they can change to another board
  or to labels in section 2 of [`change-choices.md`](change-choices.md), also with the **Board
  setup** row still there.
- **Otherwise,** compare the board and the repository with the settings:

  | Look for | If it is not there |
  |---|---|
  | No line **Board setup** in the settings | an earlier setup stopped part-way |
  | The two fields, and every option in both maps | list what is missing by name |
  | The label used as the task marker | list it |
  | A view that will do, as in step 4 point 5 | list it |

  If anything is listed, or an earlier setup stopped, say what is left, including setting
  the cards of the open tasks, wait for a yes, and go to step 6. It skips what is already
  done. If they would rather match a stage or priority to something already on the board,
  go to step 4 point 3.

  A missing label `blocked`, or cards that do not show labels, are not listed here: step 5d of
  [`SKILL.md`](SKILL.md) settles them.

  If there is a **Board view** row, it says what was agreed about the view: follow it, and do not
  ask again. If only the view is missing and there is no **Board setup** line, they may have turned it
  down before: count the board as ready, and mention the view once.

If everything is there, the board is ready. If stages share a column, mention once that
columns can be added. If they want that, go to step 4 point 6.

## 6. Make the changes

Do this only after a yes from step 3, 4 or 5, or from
[`change-choices.md`](change-choices.md). Go through it in order, and **skip whatever is
already there**, so that it can be run again after stopping part-way.

1. **Create the board** (only when a new one was agreed in step 3 of this run, or the settings
   give the board's number as `not created yet`). Get the
   ids of the repository and its owner:

   ```
   gh api graphql -f owner='<repository owner>' -f name='<repository name>' -f query='
   query($owner: String!, $name: String!) {
     repository(owner: $owner, name: $name) { id owner { __typename id login } }
   }'
   ```

   Then create it, already linked to the repository:

   ```
   gh api graphql -f ownerId='<owner id>' -f repositoryId='<repository id>' -f title='<title>' -f query='
   mutation($ownerId: ID!, $repositoryId: ID!, $title: String!) {
     createProjectV2(input: {ownerId: $ownerId, repositoryId: $repositoryId, title: $title}) {
       projectV2 { id number url }
     }
   }'
   ```

   If GitHub refuses, nothing was created. Say what it said, and ask step 2's question again.
   During a switch, follow "If the new choice cannot be used" in
   [`change-choices.md`](change-choices.md) instead.

2. **Record the board at once,** before changing anything on it. In `docs/buildhand.md`
   (written from [`starter/buildhand.md`](starter/buildhand.md) if it does not exist), set
   **Stages and priorities shown with** to `board`, keep only the part for a board, and put
   the board's owner, number, its `url` as the link, the two fields and both maps **as
   agreed**, replacing any board recorded before. Add these two rows to the board's settings:

   ```markdown
   | Board setup | unfinished, new board |
   | Board view | add `Tasks` |
   ```

   **Board setup** says `new board` or `existing board`. **Board view** says what was agreed: add
   `Tasks`, or `use` and the address of the view, or of the board, settled in step 4.

   While the **Board setup** row is there, every run of setup knows there is more to do, and no task can be
   filed or continued. On a board already marked, keep that row as it is, and change **Board view**
   only if something else was agreed since. During a switch all of
   this is already recorded: only put in the number and link of a board just created. During a
   move, the board's settings are in the record, under **New place**: read and write them there, and
   leave `## Tracker` alone.

3. **The columns.** Add the options in the stage map that the column field lacks, as in
   [Changing a field's options](#changing-a-fields-options).

   Only when the row says `new board` and the options are still GitHub's own Todo, In
   Progress and Done: reuse their ids, renaming Todo to Captured and In Progress to
   Building, and keeping Done. Keeping the id of Done keeps GitHub's own automation working.

4. **The priorities,** unless the priority field is `none`. If the field exists, add the
   options in the priority map that it lacks, in the same way. Otherwise create it:

   ```
   gh project field-create <number> --owner <owner> --name "Priority" --data-type SINGLE_SELECT --single-select-options "Urgent,Next,Soon,Someday"
   ```

   If the board has another field of that name, such as one whose `isIssueField` is true,
   call it `buildhand priority`. Record the name used.

5. **The board view,** if the **Board view** row says to add it (or, with no such row, if it
   was agreed in this run) and no view will do yet, as in
   [Adding a board view](#adding-a-board-view). A new project opens as a table, so a new
   board always needs this.

6. **The labels** that were agreed and are missing: `gh label create "<task marker>" --repo <owner/name>`,
   and the same for `blocked`.

7. **The cards of the open tasks.** List the open tasks and set each one's card from the
   stage and priority on its issue, with the Search and "Setting the card" instructions in
   [`../../reference/tracker-github.md`](../../reference/tracker-github.md). This adds
   cards that are missing and moves those whose column has changed. Search leaves out issues that
   strangers opened: give them no card, even if they carry the label. Leave every other card
   on the board alone, and skip an open issue whose `## Stage` says Done or Dropped. If a task
   has no `## Priority`, leave its card's priority empty and name the task to the person.

8. **Check.** Read the board's details again, and compare them with the settings, the label
   and the view as step 5 does. Fix what is missing, except what the person turned down.
   Never report a step as done that you did not see.

9. **Finish the record.** Set the link to the address in the **Board view** row, or, if that row
   says to add `Tasks`, to the address of the view that was added or found. Then, last of all,
   remove the **Board setup** and **Board view** rows together, in one save.

## Reading the board's details

This only reads. It works the same for a person's board and an organisation's.

```
gh api graphql -f owner='<board owner>' -F number=<board number> -f query='
query($owner: String!, $number: Int!) {
  repositoryOwner(login: $owner) {
    ... on ProjectV2Owner {
      projectV2(number: $number) {
        id number title url closed viewerCanUpdate
        owner { __typename ... on User { login } ... on Organization { login } }
        fields(first: 100) {
          nodes {
            ... on ProjectV2FieldCommon { id name dataType }
            ... on ProjectV2SingleSelectField {
              isIssueField
              options { id name color description }
            }
          }
        }
        views(first: 100) {
          nodes {
            id number name layout filter
            verticalGroupByFields(first: 5) { nodes { ... on ProjectV2FieldCommon { id name } } }
            configuration { visibleFields(first: 100) { nodes { ... on ProjectV2FieldCommon { id name } } } }
          }
        }
      }
    }
  }
}'
```

A view's address is the board's `url` followed by `/views/<view number>`.

## Changing a field's options

**The list you send replaces the whole list.** An option sent without its id is a new one,
and every card in the old one loses its column. So:

1. Read the board's details again, immediately before the change.
2. Build the full list: every option already there, in its present order, each with its
   exact `id`, `name`, `color` and `description`. Then put the new ones in, without an id,
   where they fall in the order of the stages or priorities. Leave out nothing and rename
   nothing. The one exception is the new board in step 6, point 3.
3. Write the request to a temporary file outside the repository. Each option needs a name,
   a color (`GRAY`, `BLUE`, `GREEN`, `YELLOW`, `ORANGE`, `RED`, `PINK` or `PURPLE`) and a
   description:

   ```json
   {
     "query": "mutation($fieldId: ID!, $options: [ProjectV2SingleSelectFieldOptionInput!]) { updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options}) { projectV2Field { ... on ProjectV2SingleSelectField { id options { id name } } } } }",
     "variables": {
       "fieldId": "<field id>",
       "options": [
         { "id": "<existing id>", "name": "Todo", "color": "GREEN", "description": "<as it was>" },
         { "name": "Briefing", "color": "BLUE", "description": "Questions are being asked and the Brief written" }
       ]
     }
   }
   ```

4. Send it: `gh api graphql --input <file>`.
5. Check the answer: every id that was there before is still there. If one is missing, stop
   and tell the person which column it was.

For a stage's description, use its meaning from
[`../../reference/rules.md`](../../reference/rules.md).

## Adding a board view

This works the same for a person's board and an organisation's. Read the board's details again
first, since a field added a moment ago is not in an earlier answer.

1. **Look for one that setup already added.** If there is a view named `Tasks` with layout
   `BOARD_LAYOUT` that will not do, ask whether it is the one setup added before. If it is, do not
   add another: go to point 4. If it is the person's own, leave it as it is, and name the new one
   `buildhand tasks` below.
2. **Write the request** to a temporary file outside the repository. Use the board's `id`, and the
   `id` of `Title`, of the column field, of the priority field and of `Labels`, which shows the
   blocked mark. Leave the priority out if the priority field is `none`:

   ```json
   {
     "query": "mutation($projectId: ID!, $name: String!, $fieldIds: [ID!]) { createProjectV2View(input: {projectId: $projectId, name: $name, layout: BOARD_LAYOUT, configuration: {visibleFieldIds: $fieldIds}}) { projectV2View { number name } } }",
     "variables": {
       "projectId": "<board id>",
       "name": "Tasks",
       "fieldIds": ["<Title id>", "<column field id>", "<priority field id>", "<Labels id>"]
     }
   }
   ```

3. **Send it once:** `gh api graphql --input <file>`. The answer gives the view's `number`. Its
   address is the board's `url` followed by `/views/<number>`.
4. **Check it.** The request cannot choose the field that makes the columns, so read the board's
   details again and look at that view: its layout is `BOARD_LAYOUT`, its columns
   (`verticalGroupByFields`) are the stage field in the settings, and it shows the title, the labels and,
   unless it is `none`, the priority field.

   If the columns come from another field, give the person the steps to change it by hand: open the
   view's address, then **View**, **Column field**, choose the stage field, and save. If a field is not
   shown, they add it under **View**, **Fields**, and save. Wait, and read the details again. **Do
   not add a second view.** If they would rather leave it, carry on with this view and say what it
   does not show.

If GitHub refuses to add the view, the board still works as a table: give the person the steps to do
it by hand (open the board, **New view**, **Board**, then show the priority and the labels under
**View**, **Fields**, and save), wait, and check it as in point 4.
