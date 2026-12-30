# AI tool notes

The rules never name an AI tool or model. They say what the tool must do; one short note per tool says how it does it. Every brain's settings say which tool it runs on (one line), so a chat can open the right note.

## What any AI tool needs to keep a brain
1. **A place for standing instructions** that every chat reads first, to point it at AGENTS.md (account settings, project instructions, a custom-instructions box, or a file the tool reads on its own, such as AGENTS.md). Assume a paid plan. Settings say what's needed to work right; shorter is better only when nothing is lost. Check the tool's limit at setup, and that the instructions are on for every chat (some tools let a person turn them off per chat).
   Skills or custom assistants (Claude skills, custom GPTs, Gems) aren't needed for the brain to work; settings that point to AGENTS.md are enough. A skill is only useful for sharing the architecture inside an organization.
2. **Reading and writing the brain's files** in its storage (storage/README.md), with a way to save only if unchanged. A tool that can only read can answer from a brain but can't keep it.
3. **Scheduled runs** for the audit and any sweeps, or a fallback: the person asks for the audit in a chat on a set day.
4. **Helpers** (separate agents a chat can start, each with its own model), or the chat does every step itself.
5. **Approvals:** whether saves ask the person each time, and whether that can be turned off.
6. **Its own memory:** if the tool remembers things on its own, the files still win (AGENTS.md), and the audit checks that memory for anything that never reached the files.

## Models
rules/models.md speaks in tiers, not names: **small** (cheap, fast, routine work), **mid** (everyday work and most helpers), **top** (hard judgment calls), and **most expensive** (only with the person's yes). Each tool note maps its current model names to those tiers, so only the note changes when models do.

## Notes
- claude.md: Claude (tested; the tool this was built on).
- chatgpt.md: ChatGPT and Codex (to confirm).
- template.md: for any other tool (Grok, Gemini, and others). Its owner-tested steps only; mark the rest "to confirm."
