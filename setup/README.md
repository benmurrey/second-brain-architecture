# Setting up a new second brain

Five prompts that walk anyone through setting up a second brain, from nothing to a brain that builds itself as they use it.

## How to use it
The prompts are written for Claude. On another AI tool, follow its note (ai/README.md) wherever a step names a Claude setting.
Paste all of 1-start-here.md into a new chat; it walks you through one step at a time and names the next file. Don't paste this README.

| File | Which Claude account |
|---|---|
| 1-start-here.md | The builder's, the one with a working second brain |
| 2-set-up-their-account.md | The new person's |
| 3-get-to-know-you.md | The new person's |
| 4-test-it.md | The new person's |
| 5-start-using-it.md | The new person's |

If a chat ends partway, paste the same file into a new one and say where you stopped. From part 2 on, `setup-progress.md` in the new person's folder keeps track.

## Where things are (for Claude, in part 1)
- Settings template: setup/settings-template.md.
- The voice-call rule: rules/working-with-the-person.md, Voice calls.

## What goes in the new brain
Status: the architecture is live (CHANGES.md), but these prompts haven't had a real practice run yet; do one before anyone uses them for a real brain, and until then treat any run as practice.
- A copy of setup/starter-brain/: the empty files every brain has (README.md, What every brain has). Rename changes-YYYY-MM.md to the current month, and delete each file's "Blank template" first line.
- If the person has no core yet, a copy of setup/starter-core/ (same) in their own storage, as its own folder beside the brain (rules/layers.md). Never copy someone else's core.
- The architecture: a read-only copy of this whole folder in the new person's storage, version noted in their brain's index, or, to try it, a link to a public copy (storage/github.md). A brain never edits it.
- Nothing from the builder's own brain.
- A storage note for where their files will live (storage/README.md). If there isn't one, or its steps are "to confirm," stop: the architecture's owner writes or tests it first (anyone else sends the owner a suggestion; README.md, Who changes what), from storage/template.md.

## Checks along the way
Every step is checked before the next one: first by the AI itself (fresh helper agents with no memory of the setup, where the tool can start them), then by the person with one quick check of their own (a question in a new chat, a look from their phone). Part 4 then tests the whole brain end to end. A step that fails is fixed and checked again before going on.

## Keeping it current (for Claude)
- When you learn of something that has to be set up outside the files (settings, memory, connectors, project instructions, scheduled runs, skills), add it to the right prompt as a step, and fix that prompt's step count.
- Keep the prompts free of file paths and of anything about any person. Paths go in "Where things are."
- Each prompt has to work on its own: part 2 runs before Claude can see any files. That's why "How to work with me" repeats in all five; change it in all five together.
- Changes here are changes to the architecture: only its owner makes them (README.md, Who changes what).
