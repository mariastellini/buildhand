"""Checks for the buildhand plugin. Run from anywhere: python3 tests/run.py

The plugin is made of instructions, so these checks read the text. They confirm that the
files fit together, not that an instruction works when it is followed.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = [
    "Captured", "Briefing", "Ready to build", "Building",
    "Checking", "Ready to accept", "Done", "Dropped",
]
PRIORITIES = ["Urgent", "Next", "Soon", "Someday"]
OPEN_STAGES = STAGES[:6]

problems = []


def check(ok, message):
    print(("ok   " if ok else "FAIL ") + message)
    if not ok:
        problems.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def section(text, heading):
    """The text under a heading, up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    if heading not in lines:
        return ""
    level = len(heading) - len(heading.lstrip("#"))
    start = lines.index(heading) + 1
    for end in range(start, len(lines)):
        found = re.match(r"(#+) ", lines[end])
        if found and len(found.group(1)) <= level:
            return "\n".join(lines[start:end])
    return "\n".join(lines[start:])


def table(text, first_column, second_column):
    """The rows of the table with these two column names, or an empty list."""
    rows, inside = [], False
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells == [first_column, second_column]:
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not set(line) <= set("|-: "):
            rows.append(cells)
    return rows


def check_map(rows, names, where):
    check([row[0] for row in rows] == names, f"{where} lists each of: {', '.join(names)}")
    check(bool(rows) and all(len(row) == 2 and row[1] for row in rows),
          f"{where} gives a value for every row")


def check_manifests():
    for path in sorted((ROOT / ".claude-plugin").glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
            check(True, f"{path.name} is valid JSON")
        except ValueError as error:
            check(False, f"{path.name} is valid JSON: {error}")


def check_settings_starter():
    starter = read("skills/setup/starter/buildhand.md")
    github = section(starter, "### GitHub Issues")
    jira = section(starter, "### Jira")
    labels = section(github, "#### Shown with labels")
    board = section(github, "#### Shown on a board")

    settings = dict(table(github, "Setting", "Value"))
    display = settings.get("Stages and priorities shown with", "")
    check("`labels`" in display and "`board`" in display,
          "the starter's display setting offers labels and board")
    check(bool(labels.strip()), "the starter describes the labels display")
    check(bool(board.strip()), "the starter describes the board display")

    board_settings = dict(table(board, "Setting", "Value"))
    for name in ("Board owner", "Board number", "Board link", "Stage field", "Priority field"):
        check(name in board_settings, f"the starter's board display has the setting {name}")

    board_stages = table(board, "Stage", "Column")
    check_map(board_stages, STAGES, "the board's stage map")
    check(len({row[1] for row in board_stages}) == len(STAGES),
          "a new board has a separate column for each stage")
    check_map(table(board, "buildhand", "Board priority"), PRIORITIES, "the board's priority map")
    check_map(table(jira, "Stage", "Status"), STAGES, "the Jira stage map")
    check_map(table(jira, "buildhand", "Jira priority"), PRIORITIES, "the Jira priority map")


def check_github_reference():
    reference = read("reference/tracker-github.md")
    display = section(reference, "## The display: labels or a board")
    labels = section(display, "### With labels")
    check("no such setting" in display, "a repository with no display setting uses labels")
    check_map(table(labels, "Stage", "Stage label"), STAGES, "the GitHub stage labels")
    for stage in OPEN_STAGES:
        check(f"`stage: {stage.lower()}`" in labels, f"there is a label for {stage}")
    for priority in PRIORITIES:
        check(f"`priority: {priority.lower()}`" in labels, f"there is a label for {priority}")

    operations = section(reference, "## The operations")
    for operation in ("Edit description", "Comment", "Link"):
        check(f"**{operation}.**" in operations, f"{operation} is described for GitHub")
    for name in ("### With labels", "### With a board"):
        for operation in ("Create", "Read", "Move", "Search"):
            check(f"**{operation}.**" in section(operations, name),
                  f"{operation} is described for GitHub, {name[4:].lower()}")


def code_blocks(text, language):
    """The fenced code blocks of one language, without the indent they have inside a list."""
    found = re.findall(rf"^( *)```{language}\n(.*?)^\1```", text, re.M | re.S)
    return [re.sub(rf"^{indent}", "", block, flags=re.M) for indent, block in found]


def json_block(text):
    """The first JSON example in the text, with unquoted <placeholders> turned into text."""
    blocks = code_blocks(text, "json")
    if not blocks:
        return {}
    filled = re.sub(r'(?<=[\[ ])<([^<>]+)>(?=[,\]])', r'"\1"', blocks[0])
    try:
        return json.loads(filled)
    except ValueError:
        return {}


def check_close_reasons():
    operations = section(read("reference/tracker-github.md"), "## The operations")
    for name in ("### With labels", "### With a board"):
        text = section(operations, name)
        for stage, reason in (("Done", "completed"), ("Dropped", '"not planned"')):
            lines = [line for line in text.splitlines()
                     if re.match(rf" *- (To )?{stage}:", line) and "gh issue close" in line]
            check(len(lines) == 1 and f"--reason {reason}`" in lines[0],
                  f"{name[4:].lower()}, a task moved to {stage} is closed as {reason}")


def check_display_question():
    setup = read("skills/setup/SKILL.md")
    step = setup.partition("**5a.")[2].partition("**5b.")[0]
    rows = re.findall(r"^ *\| ([^|]+?) \|", step, re.M)
    check(rows == ["Display", "Labels", "A project board"],
          "setup asks about labels and a project board")
    check("(github-board.md)" in step, "setup follows the board instructions")


def check_board_setup():
    setup = read("skills/setup/github-board.md")
    new_board = section(setup, "## 3. Agree a new board")
    for intro, names in (("- eight columns, one for each stage: ", STAGES),
                         ("- a priority on each card: ", PRIORITIES)):
        lines = [line for line in new_board.splitlines() if line.startswith(intro)]
        check(len(lines) == 1 and lines[0][len(intro):].rstrip(";").split(", ") == names,
              f"a new board is agreed with: {', '.join(names)}")
    check("- a board view named" in new_board, "a new board's view is part of what is agreed")

    changes = section(setup, "## 6. Make the changes")
    options = re.findall(r'--single-select-options "([^"]*)"', changes)
    check(options == [",".join(PRIORITIES)], "the priority field is created with every priority")
    check("| Board setup | unfinished, new board |" in changes,
          "an unfinished board setup is recorded")

    request = json_block(section(setup, "## Changing a field's options"))
    query = request.get("query", "")
    check("$options: [ProjectV2SingleSelectFieldOptionInput!]" in query
          and "updateProjectV2Field(input: {fieldId: $fieldId, singleSelectOptions: $options})" in query,
          "the request that changes a field's options sends them")
    sent = request.get("variables", {}).get("options", [])
    check(bool(sent) and "id" in sent[0]
          and all({"name", "color", "description"} <= set(option) for option in sent),
          "options are sent with their details, and existing ones with their id")

    adding = section(setup, "## Adding a board view")
    view = json_block(adding)
    query = view.get("query", "")
    check("createProjectV2View(input: {projectId: $projectId, name: $name, layout: BOARD_LAYOUT, "
          "configuration: {visibleFieldIds: $fieldIds}})" in query
          and "projectV2View { number" in query,
          "the request that adds a view adds a board, and answers with its number")
    check(view.get("variables", {}).get("fieldIds")
          == ["<Title id>", "<column field id>", "<priority field id>"],
          "the view's cards show the title, the stage and the priority")
    check("projectsV2/" not in setup and "html_url" not in setup and "databaseId" not in setup,
          "the address that did not work for a personal board is gone")


def check_changing_choices():
    """Every recorded choice can be changed, and a switch is described in a safe order."""
    text = read("skills/setup/change-choices.md")
    setup = read("skills/setup/SKILL.md")
    checklist = section(setup, "## 1. Check everything, then show the checklist")
    check("(change-choices.md)" in checklist, "setup goes through the choices after the checklist")

    choices = section(text, "## 2. Go through every choice")
    header = "| Choice | Applies to | Setting in `docs/buildhand.md` | If it changes |"
    check(header in choices, "the choices that can be changed are listed in a table")
    rows = [[cell.strip() for cell in line.strip("|").split("|")]
            for line in choices.partition(header)[2].splitlines() if line.startswith("| ")]
    covered = {(row[1], name.strip()): row[3] for row in rows for name in row[2].split(",")}

    # Everything the starter records is a choice, unless it is listed here with a reason.
    not_choices = {
        "Tracker", "Repository", "GitHub repository",     # where tasks and code are kept
        "Site", "Site id (`cloudId`)", "Project key",     # where tasks are kept
        "Automated checks",                               # found by setup, not chosen
    }
    starter = read("skills/setup/starter/buildhand.md")
    github = section(starter, "### GitHub Issues")
    board = section(github, "#### Shown on a board")
    parts = {
        "GitHub Issues": github.partition("#### ")[0],
        "a board": board,
        "Jira": section(starter, "### Jira"),
        "every project": section(starter, "## Repository"),
    }
    for where, part in parts.items():
        names = [row[0] for row in table(part, "Setting", "Value")]
        names += re.findall(r"^\*\*(Stage map|Priority map)\.\*\*", part, re.M)
        for name in names:
            # On GitHub the marker is always the same label.
            if name in not_choices or (where, name) == ("GitHub Issues", "Task marker"):
                continue
            # Anything that says how tasks are shown or found has to bring the open tasks along.
            effect = "its row only" if where == "every project" else "a switch"
            if where == "a board" and name in ("Stage field", "Stage map", "Priority field", "Priority map"):
                effect = "a new match"
            check(covered.get((where, name)) == effect,
                  f"the setting {name} ({where}) can be changed, and a change is {effect}")

    switch = section(text, "## 4. Make the switch")
    steps = re.findall(r"^### (Step [A-Z]\. .+)$", switch, re.M)
    check(steps == [
        "Step A. Record the switch",
        "Step B. Write the stage and the priority on every open task",
        "Step C. Show every open task the new way",
        "Step D. Check every open task",
        "Step E. Remove the old way",
        "Step F. Clear the record",
    ], "a switch records, writes, shows, checks, removes and clears, in that order")
    write, show = (section(switch, f"### {step}") for step in (
        "Step B. Write the stage and the priority on every open task",
        "Step C. Show every open task the new way"))
    check("--remove-label" not in write + show, "no old label comes off before the check")


# The sentences a change of choice depends on, each with the file and heading it stands under.
# They are compared whole, so that one cannot be turned round and still pass.
CHOICES = "skills/setup/change-choices.md"
BOARD = "skills/setup/github-board.md"
SETUP = "skills/setup/SKILL.md"
KEY_SENTENCES = [
    ("nothing changes before a yes", CHOICES, "# Changing the choices",
     "**Nothing is changed before the person says yes** to a list of everything that will change: no file, no task, no board."),
    ("finished tasks stay, with one exception", CHOICES, "# Changing the choices",
     "Finished and dropped tasks stay exactly as they are, with one exception: if the person chooses to take buildhand's cards off a board left behind, theirs come off too."),
    ("the basics are settled before the choices", SETUP, "## 1. Check everything, then show the checklist",
     "If one of them cannot be settled now, ask no choices and resume no switch: go to [Finish](#3-finish). 2. Follow [`change-choices.md`](change-choices.md)."),
    ("the first checklist only reads", SETUP, "## 1. Check everything, then show the checklist",
     "The checks only read: ask no question and change nothing until the checklist has been shown."),
    ("the first checklist leaves a half-made switch alone", SETUP, "## 1. Check everything, then show the checklist",
     "If `docs/buildhand.md` has a section `## Unfinished switch`, do not check the labels, the board or the Jira maps for check 5"),
    ("no link to a half-made board", SETUP, "## Showing the link to the tracker",
     "While the settings have a section `## Unfinished switch`, or the board link is `not created yet`, show no link to the board."),
    ("a board that cannot be finished is not a dead end", CHOICES, "## 1. Look for something unfinished",
     "or the person would rather not, go to section 2 **with the row still in place**"),
    ("a Jira marker in use elsewhere is refused", CHOICES, "## 2. Go through every choice",
     "**Refuse the new marker if any of them is open, or has no `## Stage` section:**"),
    ("keeping every answer changes nothing", CHOICES, "## 3. Say what will change, and get one yes",
     "**If every answer was kept,** say that nothing changes, change nothing, and go back to setup."),
    ("changes wait for a yes", CHOICES, "## 3. Say what will change, and get one yes",
     "Then show one list of everything that will change, and **wait for a yes**:"),
    ("a no changes nothing", CHOICES, "## 3. Say what will change, and get one yes",
     "This is the only yes. On a no, change nothing."),
    ("a stuck ticket can be closed", CHOICES, "## 3. Say what will change, and get one yes",
     "**offer to finish closing it** as part of the yes below."),
    ("the steps are done in order", CHOICES, "## 4. Make the switch", "Do steps A to F **in this order**."),
    ("no step starts early", CHOICES, "## 4. Make the switch",
     "Do not start a step before the one above it is finished for **every** open task."),
    ("the next step is recorded as it goes", CHOICES, "## 4. Make the switch",
     "As soon as B, C, D or E is finished, write the letter of the next one in the **Next step** row."),
    ("the switch is recorded first", CHOICES, "### Step A. Record the switch",
     "**In one save, before changing anything else anywhere,** write all of these to `docs/buildhand.md`:"),
    ("an unfinished board is replaced", CHOICES, "### Step A. Record the switch",
     "This also replaces any **Board setup** row left by a board that was never finished."),
    ("the record has its heading", CHOICES, "### Step A. Record the switch", "```markdown ## Unfinished switch"),
    ("the record has the old stage map", CHOICES, "### Step A. Record the switch", "| Old stage map | <Captured = ..."),
    ("the record has the old priority map", CHOICES, "### Step A. Record the switch", "| Old priority map | <Urgent = ..."),
    ("the record starts at step B", CHOICES, "### Step A. Record the switch", "| Next step | B |"),
    ("the priority comes from the label", CHOICES, "### Step B. Write the stage and the priority on every open task",
     "**From labels:** the task's priority label decides, even if the section says something else."),
    ("the priority on a board's task is kept", CHOICES, "### Step B. Write the stage and the priority on every open task",
     "**From a board:** keep the section. It is already the truth."),
    ("the priority in Jira comes from the old map", CHOICES, "### Step B. Write the stage and the priority on every open task",
     "**In Jira, only if the priority map is changing:** the priority the **old** map gives for the ticket's Jira priority."),
    ("step B changes nothing else", CHOICES, "### Step B. Write the stage and the priority on every open task",
     "Change no label, card, status or marker yet."),
    ("open tasks get cards", CHOICES, "### Step C. Show every open task the new way",
     "- **To a board:** do step 6 of [`github-board.md`](github-board.md)"),
    ("open tasks get labels", CHOICES, "### Step C. Show every open task the new way",
     "Then give each open task the label for its stage and the label for its priority"),
    ("open Jira tickets are updated", CHOICES, "### Step C. Show every open task the new way",
     "Leave an old label on for now; 2. the status: use Move for the stage in `## Stage`; 3. the priority: the one the new map gives for `## Priority`."),
    ("nothing is removed before the check", CHOICES, "### Step D. Check every open task",
     "**Never go on while a task is not shown the new way.**"),
    ("only stage and priority labels come off", CHOICES, "### Step E. Remove the old way",
     "- **From labels:** on each open task, take off the stage and priority labels it carries, and only those: `gh issue edit <number> --remove-label \"<label>\"`. Keep `buildhand` and every other label."),
    ("the priority section goes with labels", CHOICES, "### Step E. Remove the old way",
     "- **To labels:** remove the `## Priority` section from each open task."),
    ("cards come off only when chosen", CHOICES, "### Step E. Remove the old way",
     "- **Cards on the old board is `remove`:** follow [Taking cards off a board](#taking-cards-off-a-board). With `leave`, do nothing."),
    ("the old Jira marker goes last", CHOICES, "### Step E. Remove the old way",
     "Then, last, take off each label named in the **Old marker** row"),
    ("the record is cleared last", CHOICES, "### Step F. Clear the record",
     "Then, last of all, remove the whole `## Unfinished switch` section."),
    ("a stopped switch resumes where it stopped", CHOICES, "## 5. Finish a switch that stopped",
     "In [section 4](#4-make-the-switch), go to the step named in **Next step** and carry on from there to step F, in order."),
    ("the old board is not taken for the new one", CHOICES, "## 5. Finish a switch that stopped",
     "List the owner's boards, leaving out the one in the **Old board** row."),
    ("going back restores the Jira maps", CHOICES, "## If the new choice cannot be used",
     "In Jira the old marker, stage map and priority map are all in the record: write them back from there"),
    ("only buildhand's cards come off", CHOICES, "## Taking cards off a board",
     "This takes off only the cards of issues in this repository that carry the label `buildhand`."),
    ("the board itself is never deleted", CHOICES, "## Taking cards off a board",
     "Never use `gh project delete`, and never remove a card that is not in this list."),
    ("a new board's title is its own", BOARD, "## 3. Agree a new board",
     "**A new board's title must be one that none of the owner's boards has,**"),
    ("a switch is not finished as a board check", BOARD, "## 5. Check a board that is already recorded",
     "**If the settings have a section `## Unfinished switch`,** do not use this step:"),
    ("the agreed board view is recorded", BOARD, "## 6. Make the changes", "| Board view | add `Tasks` |"),
    ("an added view is checked", BOARD, "## Adding a board view",
     "its columns (`verticalGroupByFields`) are the stage field in the settings"),
    ("no second view is added", BOARD, "## Adding a board view", "**Do not add a second view.**"),
    ("a view's address is known", BOARD, "## Adding a board view",
     "Its address is the board's `url` followed by `/views/<number>`."),
    ("work stops on an unfinished change", "reference/rules.md", "## This repository's settings",
     "**If the settings have a section `## Unfinished switch` or a row Board setup, stop** before filing or continuing any task."),
    ("a stage is not rewritten during an unfinished change", "reference/rules.md", "## Moving a task to a new stage",
     "1. Read `docs/buildhand.md` again. If it now has a section `## Unfinished switch` or a row Board setup, stop here, before changing anything on the ticket,"),
    ("a stage that is rewritten is carried through", "reference/rules.md", "## Moving a task to a new stage",
     "Once `## Stage` is rewritten, always carry this through"),
    ("nothing is created or moved during an unfinished change", "reference/tracker.md", "## The seven operations",
     "**Before Create, and before a task changes stage, read `docs/buildhand.md` again.** If it has a section `## Unfinished switch` or a row Board setup, stop without changing anything and tell the person to finish the change by running `/buildhand:setup` again."),
    ("nothing is merged during an unfinished change", "skills/continue/stages/acceptance.md", "## 6. Merge and close out",
     "Then read `docs/buildhand.md` again: if it has a section `## Unfinished switch` or a row Board setup, do not merge."),
    ("capture stops on an unfinished change", "skills/capture/SKILL.md", "## Steps",
     "If either is there, say that the change to the setup has to be finished first, by running `/buildhand:setup` again, and stop. File nothing, and ask nothing about the idea."),
    ("continue stops on an unfinished change", "skills/continue/SKILL.md", "## Start",
     "If either is there, say that the change to the setup has to be finished first, by running `/buildhand:setup` again, and stop. Change nothing on any ticket."),
]


def check_key_sentences():
    for name, path, heading, sentence in KEY_SENTENCES:
        check(sentence in " ".join(section(read(path), heading).split()), name)

    steps = section(read("reference/rules.md"), "## Moving a task to a new stage")
    first = re.findall(r"^\d\. (.+)$", steps, re.M)
    check([line.split(" ")[0] for line in first] == ["Read", "Rewrite", "Use"],
          "the settings are read again before the stage is rewritten")
    merging = section(read("skills/continue/stages/acceptance.md"), "## 6. Merge and close out")
    check(0 <= merging.find("do\n   not merge") < merging.find("2. Merge the pull request"),
          "the settings are read again before the merge")
    for path, heading in (("skills/capture/SKILL.md", "## Steps"), ("skills/continue/SKILL.md", "## Start")):
        check(section(read(path), heading).strip().startswith(
            "Before anything else, look in `docs/buildhand.md` for a section `## Unfinished switch`"),
            f"{path.split('/')[1]} looks for an unfinished change first")


COFOUNDER = "skills/cofounder/SKILL.md"
# Whole sentences, each matched from where it starts, so that a "never" in front fails.
COFOUNDER_SENTENCES = [
    ("cofounder works without setup", "# Cofounder",
     "If `docs/buildhand.md` is missing, or records a change to the setup that is not finished, carry on as usual: do not stop, and do not ask the person to run setup."),
    ("cofounder reads the project's documents", "## Steps",
     "Read whatever exists of `CLAUDE.md`, the README, `docs/buildhand.md`, `docs/wordbook.md` and the past decisions in `docs/decisions/`, or wherever else the project keeps them."),
    ("cofounder opens the decisions that matter", "## Steps", "Open every decision that bears on the topic."),
    ("cofounder states the decision and the stakes", "## Steps",
     "State, in one sentence each, the decision to be made and what is at stake: what gets harder or more expensive if the choice is wrong."),
    ("cofounder checks them before arguing", "## Steps", "Ask whether that is right, and wait for the answer."),
    ("cofounder says early when a topic does not fit", "## Steps",
     "If the topic does not fit the project, say so first, in one sentence, and say that the debate carries on if they still want it."),
    ("cofounder opens with nothing else", "## Steps",
     "Send nothing else yet: no case for either side, and no other questions."),
    ("cofounder gives its position before the person's lean", "## Steps",
     "Say what you would do, why, and how confident you are, **before** asking which way the person leans."),
    ("cofounder names a past decision its position goes against", "## Steps",
     "If your position, or what they have asked for, goes against a past decision, name that decision."),
    ("cofounder argues for replacing a past decision", "## Steps", "Argue for replacing it if that is your position."),
    ("cofounder debates one disagreement at a time", "## Steps",
     "**Debate one disagreement at a time,** the most important first: the one that would change the decision if it went the other way."),
    ("cofounder gives way only to arguments", "## Steps", "**Give way only to an argument, never to a preference.**"),
    ("cofounder says what changed its mind", "## Steps",
     "When an argument changes your mind, say which one and what it changed."),
    ("cofounder names a past decision a proposal goes against", "## Steps",
     "**Name any past decision the person's proposals go against.**"),
    ("the person can overrule cofounder", "## Steps", "**The person can overrule you at any time.**"),
    ("cofounder does not pretend to be persuaded", "## Steps", "Do not pretend to be persuaded."),
    ("cofounder notes an overrule", "## Steps",
     "Note it as *chosen against advice, because...*, with your reason for advising otherwise and theirs if they gave one."),
    ("cofounder moves on after an overrule", "## Steps", "Then move on, and do not argue it again."),
    ("cofounder can end with questions to answer first", "## Steps",
     "**With questions to answer first,** if choosing wrong would be costly and too much is unknown."),
    ("cofounder asks for no yes when questions come first", "## Steps", "Do not ask for a yes to a decision."),
    ("cofounder says what the answers would change", "## Steps",
     "List the questions, and say what each answer would change."),
    ("cofounder restates the decision", "## Steps",
     "Restate the decision and the reasons in two or three sentences."),
    ("cofounder lists open questions before the yes", "## Steps",
     "Add the assumptions it rests on, anything chosen against your advice, and any questions still open. Then ask the person for a yes."),
    ("cofounder stops when the person wants to", "## Steps",
     "**Early,** as soon as the person wants to stop before deciding. Say in two or three sentences where the debate stands, that no decision was made, and what is still open."),
    ("cofounder does not press for a yes", "## Steps", "Do not press for a yes."),
    ("cofounder mentions capture", "## Steps",
     "If work follows from the decision, say that `/buildhand:capture` files it as a task."),
    ("cofounder does not run capture", "## Steps", "Do not run it yourself."),
    ("cofounder looks up missing facts", "## When something is not known",
     "**A missing fact** (a number, a price, what a tool can do): look it up during the debate, say what you found and where, and carry on."),
    ("cofounder names missing expertise", "## When something is not known",
     "**Missing expertise** (a legal question, how to price, how an unfamiliar industry works): say what kind of expertise is needed and who or what to consult, and list the question as open."),
    ("cofounder decides now when it can", "## When something is not known",
     "**Decide now, with the assumptions stated, whenever you can.**"),
    ("cofounder files and writes nothing", "## Never", "File a task, or create or change any file."),
    ("cofounder does not test a plan's details", "## Never", "Test the details of a plan."),
    ("cofounder does not start the work", "## Never", "Scope or start the work."),
]


def has_sentence(text, sentence):
    """Whether the text has these whole sentences, starting where a sentence, a list item or a
    paragraph starts."""
    blocks = re.split(r"\n\s*\n|\n(?= *(?:-|\d+\.) )", "\n" + text)
    for block in blocks:
        words = re.sub(r"^(?:-|\d+\.) ", "", " ".join(block.split()))
        if re.search(r"(?:^|[.?!]\*{0,2} )" + re.escape(sentence) + r"(?= |$)", words):
            return True
    return False


def check_cofounder():
    exists = (ROOT / COFOUNDER).exists()
    check(exists, "there is a cofounder skill")
    text = read(COFOUNDER) if exists else ""
    for name, heading, sentence in COFOUNDER_SENTENCES:
        check(has_sentence(section(text, heading), sentence), name)
    check("reference/rules.md" not in text, "cofounder does not follow the rules for tasks, which need setup")
    description = re.search(r"^description: (.+)$", text, re.M)
    starts = re.search(r"(?:^|\. )Use when someone says ([^.]+)", description.group(1) if description else "")
    for phrase in ("cofounder mode", "let's decide direction on X"):
        check(bool(starts) and f'"{phrase}"' in starts.group(1), f'cofounder starts on "{phrase}"')


def check_every_skill_is_listed():
    commands = re.findall(r"^\| `/buildhand:([a-z-]+)", read("README.md"), re.M)
    skills = sorted(path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md"))
    check(sorted(commands) == skills, f"the README's commands are the skills: {', '.join(skills)}")
    for path in ("CLAUDE.md", "skills/setup/starter/project-index.md"):
        listed = re.findall(r"^- `/buildhand:([a-z-]+)", read(path), re.M)
        check(sorted(listed) == skills, f"{path} lists every skill")


def check_no_choice_is_final():
    banned = ("never offer labels", "does not move a repository from one to the other",
              "the choice is made", "keeps the display already chosen", "without asking about it")
    found = [f"{path}: {phrase}" for path in ("skills/setup/SKILL.md", "skills/setup/github-board.md",
                                               "reference/tracker-github.md", "README.md")
             for phrase in banned if phrase in " ".join(read(path).split())]
    check(not found, "nothing says a choice cannot be changed" + "".join(f"\n       {f}" for f in found))


def check_links():
    """Every relative link in a Markdown file leads to a file, and to a heading if it names one."""
    def anchors(path):
        headings = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M)
        return {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}

    broken = []
    files = [path for path in ROOT.rglob("*.md")
             if not {".buildhand", ".git", "node_modules"} & set(path.relative_to(ROOT).parts)]
    for path in files:
        # A starter's links are relative to the place it is written to, not to where it is kept.
        if "starter" in path.parts:
            continue
        for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target):
                continue
            file_part, _, anchor = target.partition("#")
            destination = (path.parent / file_part).resolve() if file_part else path
            if not destination.exists() or (anchor and anchor not in anchors(destination)):
                broken.append(f"{path.relative_to(ROOT)} -> {target}")
    check(not broken, "every link between files works" + "".join(f"\n       {b}" for b in broken))


check_manifests()
check_settings_starter()
check_github_reference()
check_close_reasons()
check_display_question()
check_board_setup()
check_changing_choices()
check_key_sentences()
check_cofounder()
check_every_skill_is_listed()
check_no_choice_is_final()
check_links()

if problems:
    print(f"\n{len(problems)} problem(s) found")
    sys.exit(1)
print("\nAll checks passed")
