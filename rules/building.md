# Building: structural changes, build mode, and the finish check

## What counts as structural
A change to how a brain or this architecture is organized, routed, or saved: a new, changed, or removed rule of that kind; a new top-level folder or a new kind of folder; a change to the index's structure; or moving or renaming existing files or folders.

Not structural, so any chat just does it and adds its pointers: new knowledge, including a new or changed preference about how the person wants work done; a fact or entry in an existing file; a new knowledge file (a meeting note, a person's file); a new folder that follows an existing pattern (a project folder, a topic's docs/, a planned main folder); a row in an index; a pointer. Neither is splitting an oversized file, done by the audit or a build-mode chat (rules/files-and-pointers.md, Size), or archiving, except a main folder (rules/archiving.md).

## Build mode
- On: when the person says "treat this as a build" or similar; when working through a build or migration list; and in a project whose instructions say build mode is on, where it's on in every chat and every resumed session.
- Off, outside such a project: at a new chat, or when a fresh session picks up the conversation (unless the person says it's still a build); when the task that started it is done; or when they say so. If unsure, ask.
- Only for the brain's builder (the settings name them; if not, the brain's owner), never for anyone else who uses the brain.
- At its start, offer to go through the brain's open questions and unfiled inbox notes first.
- If another build chat may be open, say so before a structural change.
- If the builder asks for a structural change while it's off, ask "Treat this as a build?" Yes turns it on.
- Otherwise, outside build mode, a structural change goes to the brain's inbox as a note and the person is told. A change aimed at this architecture folder: from its owner, an inbox note in their brain for their build list; from anyone else, a suggestion to the owner (rules/layers.md). The one exception is a correction to the brain (never to this folder) that the builder approves in the chat (rules/saving.md).

## Before a structural change
1. Explain the issue and plan plainly.
2. Say what it could break, and how you'd know.
3. Check the plan three ways: your own view; Interpretable Context Methodology (small routing files, load only what's needed, one home per fact, a review after each step); and Anthropic's context guidance (minimal always-loaded instructions, files loaded when needed, nothing conflicting). Say where they differ.
4. Who decides: decide on your own, and say so in one line, when all three agree and the choice is easy to undo and sits inside a plan the person approved. The person decides when the sources disagree, when it changes how they work, or when it's hard to undo. A structural change always waits for the builder's yes; their yes to a plan covers that plan's steps, and you decide the smaller choices inside them.

## After it: the finish check
1. Fresh reviewer agents that didn't do the work check it: is it right, is it in the right place, will it be used? Give them files, not your summary.
2. One self-test per way the change could break, each given only the changed files and a made-up case.
3. Run the test set (tests/test-set.md) and the walk test: a fresh agent with no memory opens the front door, does a real task, and reports where it got lost or read too much.
3a. If this tool can't start helper agents, do the review and self-tests as separate passes yourself, say so, and give a ready-to-run block for a tool that has helpers.
4. Fix what fails and rerun. Only then tell the person it's done, and walk them through their own test, step by step: where to go (a new chat, their phone), the exact words to paste in a code block, what a pass looks like, and what to tell you if it fails. For a change to this architecture, give at least one such test for each thing that changed.
5. Write a short wrap-up note in the brain (what changed, what's half done, what's next) for the next build session.

## New workflows and skills
See rules/workflows.md; consider the brief (rules/brief-list.md).

## Restructuring safely
A big one: rules/mock-up.md first. Main folders: rules/main-folders.md. Before moving or renaming files: find everything that points to them, inside the brain and out (settings, project instructions, scheduled tasks' prompts, skills, saved pages), propose a move map, check what it could affect, and get the person's yes. Splits follow the same steps without the yes. Move text word for word; never delete; move superseded copies to the archive folder. Leave a redirect line at each old spot, or one page of old names.

## Instructions outside the brain
Account settings, project instructions, and skills only point to the files; they never restate a rule, because copies drift. The brain keeps one list of every place instructions live (settings, project instructions, skills, scheduled tasks' prompts, the AI's memory) and whether each is in use; the audit checks it. When the person asks to change them, give the full text to paste, and note in the brain whether each text was pasted and seen working.

## Adding an always-on check
A check every chat must run earns its place only if a miss causes real harm, can happen silently, and applies everywhere; otherwise make it a trigger where it matters.

## Changes to this architecture
A change here reaches every brain at once. Make it only in build mode, from this folder, and run the full finish check. Record it in CHANGES.md with a new version number and update the version line in AGENTS.md.
