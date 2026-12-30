# AI tool note: Claude

Covers every item in ai/README.md. Tested on the Claude apps (web, desktop, phone, voice) with a OneDrive brain.

- **Standing instructions:** account settings (the personal preferences box) for every chat on the account; project instructions for chats in a project. Both should only point to AGENTS.md and the brain (rules/building.md, Instructions outside the brain). A fresh session picking up a long conversation gets no new instructions, so AGENTS.md step 1 has it re-read on its own. To confirm: the length limit of the settings and project instruction boxes; check the current limit before relying on a number.
- **Files:** through connectors (for example Microsoft 365 for OneDrive); on a computer, through folders the person adds in the desktop app. Saves through a connector may ask for an approval tap unless an admin allows "Always allow."
- **Scheduled runs:** scheduled tasks. They can run in the cloud through connectors (no computer needed; whether they can move files there: the storage note) or on the person's computer (needs it on and the app open; can move files). A scheduled run can't tap approvals (rules/saving.md, Nobody there to approve).
- **Helpers:** some Claude apps let a chat start helper agents and pick each one's model; others don't. Where it can't, the chat does the step itself.
- **Memory:** Claude's own memory, if on, is checked by the audit; the files win.
- **Models (tiers in ai/README.md), as of Dec. 2026:** small: Haiku; mid: Sonnet; top: Opus; most expensive: Fable (only with the person's yes). Update this line when models change.
