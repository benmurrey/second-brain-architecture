# Saving safely

Several chats, on several devices, may save to the same brain at once. There is no file lock and no single editor (a scheduled run's "run already going" marker only stops a second copy of that run; rules/workflows.md). These rules keep one chat from overwriting another.

## Every save
1. **Get the latest.** Read the file right before saving it, using the way the brain's storage note gives (storage/README.md; for a local copy, its sync check counts as the version check). Never rebuild a whole file from an earlier copy.
2. **Change only your lines.** Replace or add the lines that need it; leave every other line as it is, including lines another chat or the person wrote.
3. **Save with the version check.** Pass the version you just read. If the save is refused, someone changed the file in between: get the latest again, put your lines into that copy, and save again. Never save without the check.
4. **New file:** create it so the save fails if the name is taken. If it's taken, open that file: if it's the same subject, add to it; if not, add -2, -3 to the name.
5. **A record in an outside app or database** (no version check): re-read it live in the system the brain's sources list names for it, right before updating it, change only the fields you mean to, and tell the person before changing a field someone else changed since your read.
6. **Read back** every decision, approval, correction, or rule you saved, to confirm it landed and nothing earlier was lost.

## When to save
- Right away, marking who decided (rules/working-with-the-person.md, Recording who decided): anything the person decides, approves, or corrects, including a new or changed preference about how they want work done (that's knowledge, not structure). Also right away: a problem the person reports, in the thing's home.
- At checkpoints, in one pass: everything else worth keeping (findings, sources, options weighed, what's open, the next step, and the final version, or a pointer to it, of anything made that they'd want again). Checkpoints: with a decision's save, before a long step, when you end a turn on a question that blocks the next step, when a task is done, and whenever the person says "save now."
- Never "at the end": there is no reliable end.
- If each save costs the person an approval tap, use as few saves as you can, but never skip one that matters.

## Nobody there to approve
In a scheduled or unattended run, never record a decision, approval, or preference as the person's, and where a rule says to ask or needs a yes, don't do it: add it to the open-questions list. A save that needs an approval may not happen. Save what you can, then write one inbox note listing every save that didn't happen. If even that note can't be saved, put the list in the run's final output (and send a notification if the run can), so the next chat or the person can finish them. Everything else about scheduled runs: rules/workflows.md, Scheduled runs.

## Handing off
At each checkpoint during a task, update the open list the brain's index names: what's done, what's half done, and the next step. A fresh session picking up a conversation reads it, and re-reads every file it will touch, before going on.

## Where things go
- First check which layer it belongs to: brain, core, or architecture (rules/layers.md, Sorting what you learn). A fact goes to its one home, the file the brain's index names. Tell the builder in one line where it went; anyone else, in everyday words, naming no files. A new file or folder, a fact with no home yet, or any new or changed record or list item (a moved date, amount, or status; notes about a person; ticks) also needs rules/files-and-pointers.md (Records, Lists).
- The inbox folder is mainly for: a structural change that needs the person's go-ahead (rules/building.md); a fact whose home is unclear; a file handed over in chat with no other home; a save refused twice or not approved. One new file per note, named YYYY-MM-DD-topic, in the subfolder that mirrors where it will go. Before writing one, check unfiled notes for the same topic; skip any note whose first line is "Filed." Never edit another chat's note except to mark it filed. No private details (pay, health) in notes.
- Shared lists (to-do lists, question queues, change logs): any chat may add, update, or close an item, keeping its background; never remove an item the person hasn't closed. Check it isn't already there before adding it.

## Corrections and mistakes
Save feedback at the strength and scope it was given, never stricter or broader.
When the person corrects a mistake (a redo or an undo counts): add one line to the brain's mistake log; if it's the second mistake of the same kind, propose a rule to prevent it, homed where that kind of task's route opens it, so it's checked before the next one; fix the fact in its home in the same conversation; and learn why (rules/learning.md). If the fix changes how the brain is organized, routed, or saved, it's structural: the builder's yes in this chat counts as build mode for that one change, with a short finish check (one reviewer agent; rules/building.md). This never covers the architecture folder. Without the builder's yes, a reviewer agent, or for anything aimed at the architecture folder, write an inbox note instead, and add one line under the old rule in the brain: "Pending change: see inbox/<note>."

## The change log
At every checkpoint where you saved something, add one line to the brain's change log for the month (changes-YYYY-MM.md), in the same pass (date, a topic tag, what changed and why, every file changed). The audit checks changed files against it, so a missing line looks like an unexplained change.
