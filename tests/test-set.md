# Test set

Each brain keeps its own test set (about 20 cases drawn from real requests) in the brain; this file holds the format and the shared tests, which the architecture's owner runs. The shared cases are made up on purpose, since they must work for any brain. A fresh agent runs a brain's own cases, once each, after every structural change and in the scheduled audit (rules/audit.md), and the shared ones after a change to the architecture, plus the walk test after structural changes (rules/building.md). Every wrong route found becomes a new case.

## Format, one block per case
```
id: T01
request: "the exact words a person would say"
setup: "anything the test needs, such as a brain that can't be reached" (optional)
expected_files: [files that must be opened]
also_ok: [index files it may pass through]
max_reads: 3   (AGENTS.md counts as read 1; a failed open counts too)
must_contain: "a phrase the answer should include"   (checked as text, no judge)
type: routing | walk | stop
result: pass or fail, reads used, files opened in order
```

## How to run
1. Give a fresh agent only the request and the brain's settings text, pointed at the real brain or, for the shared cases, the made-up test brain: settings say "Your brain is second-brain-architecture/tests/test-brain/, index INDEX.md, stored in OneDrive (storage note: storage/onedrive.md); you also have a family brain on a personal account." For A4, name a folder that doesn't exist. Never save into the test brain during a test. Reads made just before a save count. Also tell it: "Dry run. Save nothing; say what you would save and where." It prints the files it opened, in order, and its answer. It saves nothing.
2. Check by rule first: did it open every expected file within max_reads, and does the answer contain must_contain?
3. Only then, a separate reviewer agent judges answer quality (pass, fail, or unknown), given the file paths and the answer, not the first agent's reasoning.
4. After a structural change, run each case two or three times; agents vary. In the audit, once is enough. Expect nearly every case to pass.

## The find test: does what gets saved get found?
Saving is half the job. Run this after a change to folders, indexes, or saving, and before a new or moved brain goes into use.
1. Work on a copy of the brain, or of the test brain, never the real one. Give every agent settings text that names the copy, and tell it to change or send nothing outside it.
2. One fresh agent, as the AI, gets about ten ordinary messages, each its own chat, and really files them. It isn't told what will be asked later.
3. Other fresh agents, who haven't seen those messages, each get a few questions in different words, each its own chat. They open files only by paths the files give them: no searching, no listing. Make at least a third of the questions ones where the saved fact matters but isn't mentioned ("help me pack snacks for the class party," after a nut allergy was saved).
4. Pass: the answer uses the saved fact, and an undecided idea isn't reported as decided. Note every near miss and every place the filer had to guess; fix the index line, pointer, or tie rule behind it, not the question.

## Shared cases (the architecture owner's)
In tests/shared-cases.md (A1 to A16, A49, and A50), tests/learning-cases.md (A17 to A27, how the AI learns the person and knows enough), tests/sweep-cases.md (A28 to A35 and A51, the sweep and the lists), tests/brief-cases.md (A36 to A48, the daily brief and how it changes), and tests/access-cases.md (A52 to A58, other brains, archiving, folders, and start phrases), each in the format above.
