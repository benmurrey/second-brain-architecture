# Storage note: GitHub (to confirm)

For a brain kept in a Git repository on GitHub, and for reading this architecture from a public one (last section). Covers the items in storage/README.md; steps marked "confirm" haven't been tested.

- **Record:** the repository's main branch on GitHub.
- **Ways in:** Claude's GitHub connector, if the organization allows it (confirm at setup); a clone on a Mac or PC; a public repository's plain links can be read from any chat (reading only).
- **Modes:** usually local first: work in the clone, then push. Phone chats can read through the connector or plain links; saving from a phone needs the connector to write (confirm).
- **Get the latest:** pull before reading for a save.
- **Save only if unchanged:** commit only your lines and push; a rejected push means someone else pushed first: pull, keep both changes, push again. Never force-push.
- **Who pushes:** only the people the brain names; turn on two-factor login.
- **New files:** check the name isn't taken after pulling.
- **Limits:** Git keeps every version, so moves and deletes can be undone; still follow the archive rule. Never put secrets in a repository, public or private.
- **Mac and PC:** GitHub Desktop or the git command; the clone's folder is chosen at setup. Keep it out of any synced cloud folder (OneDrive, Dropbox, Google Drive, iCloud), because syncing can damage it; Documents/GitHub is the usual place, unless the computer syncs Documents to the cloud.

## Before publishing anything
- Each commit carries its author's email address, and anyone can see it in a public repository. Before the first commit, turn on GitHub's private email setting and use the no-reply address it gives in the Git app. Changing it later doesn't clean commits already published.
- Look through every file first, including hidden ones (.gitignore keeps out .DS_Store and similar). Making a private repository public also shows its old versions.

## Reading the architecture from a public repository
- Plain links to single files work with no connector or account (tested Dec. 2026). The repository's main page can fail; link to files, not to it.
- An AI tool's web reader may return a summary instead of the exact text. Rules need exact wording, so a brain in regular use should read a copy in its owner's own storage (setup/README.md) and use the link only to look, or to get a newer version.
