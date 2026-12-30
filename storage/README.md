# Storage notes

The rules never name a storage place. They say what any place must do; one short note per place says how to do it there. Every brain's settings name its storage note.

## What every storage note covers
1. **Where the record is.** Which copy wins when two copies differ (a cloud copy, a Git repository, or the only copy on one computer).
2. **Ways in.** Which devices and apps reach the record (phone, web, a Mac, a PC, an overnight scheduled run) and how: a connector, a synced folder on a computer, or a repository.
3. **Modes.** Cloud only (reachable from anywhere, slower, each save may need an approval tap); local only (fast, private, only on that computer, no phone); or local first with a cloud fallback (work off a synced folder on the computer when it's there, the cloud everywhere else). The brain's index says which mode it uses.
4. **Get the latest, with a version.** How to read a file so the save can tell if someone changed it since.
5. **Save only if unchanged.** The version check, and what to do when a save is refused.
6. **Local copies.** If a synced folder is used: the sync check before reading for a save and again right before writing (compare size and modified time with the record; if either differs, use the record and tell the person). That check is the version check for a local write. After writing, look for conflict copies and fix them right away.
7. **New files** fail if the name is taken.
8. **Limits.** Can it delete or move files, search reliably, or save without an approval tap? What does an unattended run do when it can't?
9. **Mac and PC differences,** if any (folder paths, sync apps).

## Notes
- onedrive.md: OneDrive (work or personal), through the Microsoft 365 connector and, optionally, a synced folder.
- google-drive.md: Google Drive.
- dropbox.md: Dropbox.
- github.md: a Git repository on GitHub.
- local-only.md: files on one computer, no cloud.
- template.md: for any place without a note. The architecture's owner fills it in, in build mode, before setup uses it (anyone else sends a suggestion); confirm every step works before trusting it.

Notes marked "to confirm" have steps not yet tested. Setup waits until the architecture's owner has tested them and fixed the note.
