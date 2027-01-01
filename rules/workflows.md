# Workflows and skills

A workflow is a repeatable task kept in a brain (for example, turning a published report into a one-page summary): its steps, what it needs, and what a good result looks like. A skill is the same thing packaged for an AI tool's own skill feature. In a brain, either one can be a whole folder, not a single file: an index plus as many short files as it needs (its rules, examples, checklists, past rulings), which is what lets it hold more detail than a one-file skill. Moving an existing tool skill into a brain means rebuilding it as such a folder from its original material, then retiring the tool copy once the folder works.

Where to find the next one: the brain's recurring-tasks list, if it has one, marks each task judgment, machine, or machine then judgment. A mark says what could be handed off; it's never a yes to send, post, decide, or schedule (AGENTS.md, Always).

## Testing a new workflow
When the person builds a new workflow in their brain (a repeatable task, like turning a published report into a one-page summary), offer to test it before it's trusted: run it once on a real example, have a fresh helper agent check the result against what the person asked for (where the tool can start helpers), then walk the person through running it themselves, step by step, with the exact words to paste. Save the example and what a good result looks like as a case in the brain's test set, so the audit can rerun it. If they skip it, mark the workflow untested.

## Built for the person first; shared as a separate step
Build every workflow or skill for its owner first, as capable and reliable as it can be, with full use of their brain and core (their readers' preferences, their past rulings). Sharing never limits how it's built. Where keeping the method, steps, and examples inside its own folder costs nothing, do that by habit; where drawing on the brain makes it better, draw on it.

Sharing is its own step, only when the person wants to hand one over. Then make a shared version, leaving theirs untouched:
- Its own folder, with its own short index: what it does, what it needs (inputs, tools, connectors), its steps, and what a good result looks like.
- No private facts and nothing about other people; examples are made up or cleared for sharing.
- Where the owner's version draws on their brain, the shared version names a slot instead ("this brain's notes on the reader, if any"), with a sensible default when the slot is empty. It never points into anyone's brain or core.
- Checks before it's shared: run the check script on the shared folder alone (any link leading outside it shows as broken) and with the owner's names list; then a fresh helper runs it in the made-up test brain (tests/test-brain/), and it fails if it trips on a missing note or turns up anything personal. Start with one, share it, and learn from what breaks.
- It says who owns it and its version. People it's shared with get a read-only copy or link; changes come from the owner; their ideas come back as suggestions, saying who they're from.
- Hand it over as the whole folder, or package it as a skill for the other person's tool (most skill features take a folder of files; ai/README.md). Do this in build mode, since it may move files.

## Scheduled runs
Any run that starts on a schedule (the audit, a sweep, a brief, a reminder):
- **Tested before it's trusted:** a dry run on real cases that saves and sends nothing, checked against what the person wants. It names its model (rules/models.md).
- **Keeps a run log:** the log its index names, read first (the audit's is the brain's audit-log.md; another task's is usually `run-log.md` in its own folder): each run's date, what it covered, where it stopped, and what it couldn't do. The next run starts where the last completed one stopped.
- **Doesn't run twice:** at its start it looks for a "run already going" marker (a dated line at the top of its run log); if a recent one is there, it stops; otherwise it adds one and removes it when done. A marker much older than a normal run is stale: note it and go on. It marks the run; it doesn't lock files (rules/saving.md).
- **Checks cheaply first:** on a quiet day it looks only for anything new, and stops if there's nothing (a brief still goes out).
- **Proposes patterns, never saves them:** a run that reads what the person did puts patterns and outliers on the open-questions list (rules/learning.md).
- **Limits previews:** its output and notifications give short summaries, not whole messages or files, and sensitive details (pay, health, private matters) stay out of pointers, notifications, and file names.
- **Changes nothing outside the brain** unless a standing exception the person named, listed in the brain, covers it (AGENTS.md, Always).
- **Flags when it's overdue:** a chat or the audit that sees a run log past its schedule says so.
- **Can't ask anyone:** rules/saving.md, Nobody there to approve.
