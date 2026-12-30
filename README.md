# The architecture folder

**Job:** say how every second brain works, for any person, in any storage place. It holds no facts about any person, organization, or family; those live in each brain.

**Read first:** AGENTS.md. Everything else here is opened only when AGENTS.md's table says so.

**What's here**
- AGENTS.md: the front door, the only start-up read.
- CHANGES.md: the version log, newest first.
- rules/: the rules, each opened only when AGENTS.md says.
- storage/: what any storage place must do (README.md), a note per place, and a template.
- ai/: what any AI tool must do (README.md), a note per tool, and a template.
- tools/check_files.py: mechanical checks (file sizes, broken references, files nothing points to, personal names). It exits with an error when it finds a problem.
- tests/: test set (test-set.md), shared cases (shared-cases.md, learning-cases.md), and a made-up brain for them (test-brain/).
- setup/: the step-by-step setup for a new brain (README.md, five prompts, settings-template.md, starter-brain/, starter-core/).

**Don't load** for ordinary work: rules/building.md, rules/audit.md, tests/, setup/.

**Three layers:** this architecture (how any brain works), each person's core (how they operate everywhere), and each brain (one part of their life). See rules/layers.md.

**What every person has:** a core folder of their own, beside their brains, never handed off with this folder (setup/starter-core/).

**What every brain has:** settings text that names the brain, its index, its storage and storage note, its AI tool, the person's core, its builder, and the person's other brains, and points to AGENTS.md; an index that names the brain's scope, its storage mode (cloud, local, or local first), open list, mistake log, change log, and inbox; an inbox folder (subfolders mirror the brain's folders); a mistake log; a change log per month (changes-YYYY-MM.md, newest first); an open-questions list; an open list (what's in progress, what's next); a patterns file (patterns.md: what the person wants to change, then observed patterns); a sources list (what the AI reads for the person, how, and which system wins for each kind of information); a list of where instructions live; standing exceptions, if any; an audit log (its schedule, model, and each run); a list of personal names for the name check; its own test set (about 20 real requests); a scheduled audit with its own schedule; an archive folder.

**Versions:** a read-only copy notes its version in the brain's index and is updated by replacing it whole.

**Who changes what:** this folder has one owner: the person whose own settings say they own it. Only the owner changes it, in build mode, then the full finish check (rules/building.md). Everyone else reads it and never edits it; each person owns their core and their brains. Anyone else's idea for this folder goes to the owner as a suggestion (rules/layers.md). The owner keeps two separate lists in their own brain, named in its index: their architecture build list, and suggestions from others, each with who sent it and when.

**Check:** each brain's audit runs tools/check_files.py on this folder with its own names list and finds nothing.
