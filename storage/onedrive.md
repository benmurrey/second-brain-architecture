# Storage note: OneDrive

For a brain in OneDrive (work or personal; a personal Microsoft account connects on Claude's Free, Pro, Max, and Ultra plans, not Team or Enterprise, per Claude's help page, Dec. 31, 2026), reached through Claude's Microsoft 365 connector and, optionally, a folder synced to a computer by the OneDrive app. Covers every item in storage/README.md.

- **Record:** the cloud copy.
- **Ways in:** the connector from any device (phone, web, desktop, scheduled runs); a synced folder on a Mac or PC when that computer is on and the chat can reach its files.
- **Modes:** cloud only, or local first with a cloud fallback. The brain's index says which.
- **Paths:** give the connector each path from the drive root (the full path from the top of the drive, not from a shortcut or a shared view), after the drive's ID: file:///<drive ID>/<folder>/<file>. The ID shows in the address the connector's folder search gives for any folder. Setup finds it once and puts this address in the settings. A folder at the top of the drive may not open by path ("Invalid request"); find it with the folder search and open it by its item ID. Files and subfolders open by path.
- **Get the latest (cloud):** read the file with `?as=file` added to its address; the result gives its version. A failed or rate-limited read gets one retry; if it fails again, the hard stop applies (AGENTS.md).
- **Save only if unchanged (cloud):** pass that version as `ifVersion`. A refused save means the file changed: read it again, put your lines into the new copy, save again.
- **Local first:** when the synced folder is reachable, read and write there, after the sync check (storage/README.md, item 6) against the connector's folder listing. If the check fails or the folder isn't reachable, use the connector. Conflict copies have the computer's name added to the file name.
- **New files (cloud):** create with conflict behavior "fail."
- **Limits:** the connector's tools differ by account: some list delete, move, and rename, and some don't (both seen Dec. 2026; none tested). If yours lists them, try each on a throwaway file before relying on it; deleting still needs the person's yes. If not, mark a finished note filed on its first line, and moves happen on a computer with the folder synced. Search is unreliable, and new files may not show in it at first; use the indexes and exact paths. A folder listing can leave files out (observed Dec. 28, 2026); open a file by its path before calling it missing. Each connector save may need an approval tap unless an admin allows "Always allow" for its write tools. A scheduled run that can't save follows rules/saving.md, Nobody there to approve.
- **Upload:** on the OneDrive website, "Folder upload" brings in a folder you already have; "Folder" only makes an empty one.
- **Mac and PC:** on a Mac the synced folder is usually under ~/Library/CloudStorage/OneDrive-<account>; on a PC, under the user folder as OneDrive - <account>. Confirm the exact path at setup. Never keep a live Git folder inside a synced folder (storage/github.md, Mac and PC).

**Files handed over in chat:** if the connector can't upload one (a PDF or photo, say), say so, and ask the person to add it to the right docs/ folder themselves.
