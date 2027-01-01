#!/usr/bin/env python3
"""Mechanical checks for a second brain (standard library only). Changes nothing.

Usage: python3 check_files.py <folder> [--entry FILE] [--names "Name1,Name2"]
                              [--arch ARCH_FOLDER] [--skip "archive,09-archive"]

Reports: files over the size caps; broken file references; files nothing points
to, followed outward from the entry file; and, with --names, any file holding one
of those names (any case). Text in code blocks is never read as a reference.
Text in `backticks` counts only when it names a file that exists (it can make a
file reachable but is never reported broken), so name files that exist
elsewhere (e.g. in a new brain) that way. Paths with spaces work inside Markdown
links, [text](My Folder/My File.md) or <My Folder/My File.md>, and in backticks.
--arch lets a brain's references to architecture files (e.g. rules/saving.md, or
second-brain-architecture/rules/saving.md) resolve; the architecture's starter
and test brains (setup/starter-*, tests/test-brain/) never count, so a file the
brain must have of its own isn't satisfied by their copies (a full path into
them still resolves).
Data folders: a folder whose README or index has "Data folder" in its first two
non-blank lines is exempt, with everything under it, from the size and
unreachable checks (its index says its size, how long it's kept, and any
personal data; rules/files-and-pointers.md).
Caps: AGENTS.md about 1,000 tokens; other indexes and READMEs about 800; other
files about 1,000 words.
Exits 1 when it finds anything, else 0.
Links into a skipped folder count as fine when the file is there. Stray system
files (.DS_Store and similar) are listed as a notice and don't change the exit code.
Known limits: a bare file name with spaces, outside a link or backticks, is
found by trying the words before it on the same line, so a real file resolves,
but a broken one is reported by its last words only; one-word folder names that
don't exist aren't flagged.
"""
import os, re, sys, argparse
from urllib.parse import unquote

WORD_CAP = 1000          # about 1,000 words per file
ROUTER_TOKEN_CAP = 800   # indexes and READMEs (tokens: the larger of words x 1.3 and characters / 4)
AGENTS_TOKEN_CAP = 1000  # the front door, AGENTS.md, only
STRAY = (".DS_Store", "Thumbs.db", "desktop.ini")
EXTS = (".md", ".csv", ".py", ".txt")
REF = re.compile(r"\]\(<([^>\n]+)>\)|\]\(([^)#\n]+?)(?:#[^)\n]*)?\)|(?<![\w/.<>-])((?:[\w.-]+/)*[\w.-]+\.(?:md|csv|py|txt)|[\w.-]+/(?![\w.-]))")
FENCE = re.compile(r"(```|~~~).*?\1", re.S)       # code blocks aren't references
TICK = re.compile(r"`([^`\n]*)`")                   # `inline code`: a reference only if it exists
ANGLE = re.compile(r"(?<!\])<([^<>\n]+\.(?:md|csv|py|txt))>")  # <path with spaces.md>

def is_router(f):
    b = os.path.basename(f).lower()
    return b in ("agents.md", "readme.md") or b.endswith("index.md")

def files(root, skip):
    for d, dirs, fs in os.walk(root):
        # --skip names top-level folders only (a brain's own archive), so nested ones are still checked
        dirs[:] = [x for x in dirs if os.path.relpath(os.path.join(d, x), root) not in skip and x != "node_modules" and not x.startswith(".")]
        for f in fs:
            if f.endswith(EXTS):
                yield os.path.relpath(os.path.join(d, f), root)

def refs(text):
    """Return (sure, maybe): sure = {ref: [longer forms to try first]}; maybe = refs from backticks."""
    sure, maybe = {}, set()
    body = FENCE.sub("", text)
    for m in TICK.finditer(body):
        r = m.group(1).strip().strip("'\"")
        if re.search(r"\.(md|csv|py|txt)$|/$", r) and "://" not in r and not r.startswith("<"):
            maybe.add(r)
    body = TICK.sub(" ", body)
    for m in ANGLE.finditer(body):
        sure.setdefault(m.group(1).strip(), [])
    body = ANGLE.sub(" ", body)
    for m in REF.finditer(body):
        bare = m.group(3) is not None
        r = (m.group(1) or m.group(2) or m.group(3) or "").strip()
        if not r or "://" in r or r.startswith(("<", "mailto:")):
            continue
        r = unquote(r)
        longer = []
        line = body[body.rfind("\n", 0, m.start()) + 1:m.start()][-150:]
        if bare and line.endswith(" ") and not line.endswith("  "):
            # maybe a name with spaces: try the words before it on the same line, longest first
            words = line.split(" ")
            for k in range(min(len(words) - 1, 8), 0, -1):
                pre = " ".join(words[-k - 1:]).lstrip("([*_\"'“‘>:;,")
                if pre.strip():
                    longer.append(pre + r)
        sure.setdefault(r, []).extend(longer)
    return sure, maybe

ARCH_ALL = set()

def arch_ok(r, archf, arch_name):
    """True if r names a file or folder in the architecture folder (with or without its folder name)."""
    if not archf:
        return False
    if arch_name and r.startswith(arch_name + "/"):
        r = r[len(arch_name) + 1:]
    n = os.path.normpath(r).lstrip("./")
    return n in archf or n in ARCH_ALL or any(x.endswith("/" + n) or x.startswith(n.rstrip("/") + "/") for x in archf)

def data_folders(root, allfiles, text):
    """Folders whose README or index says "Data folder" in its first two non-blank lines."""
    out = set()
    for f in allfiles:
        if is_router(f) and f.endswith(".md"):
            head = [l for l in text[f].splitlines() if l.strip()][:2]
            if any("data folder" in l.lower() for l in head):
                out.add(os.path.dirname(f))
    return out

def in_data(f, dfs):
    return any(d == "" or f == d or f.startswith(d + "/") for d in dfs)

def resolve(root, src, r, allfiles, skip=()):
    """Return a list of files r points to, [] if a folder with nothing to link, or None if broken."""
    for cand in (os.path.normpath(os.path.join(os.path.dirname(src), r)), os.path.normpath(r)):
        if cand in allfiles:
            return [cand]
        if os.path.isdir(os.path.join(root, cand)):
            inside = [x for x in allfiles if os.path.dirname(x) == cand]
            routers = [x for x in inside if is_router(x)]
            return routers or inside
        if cand.split(os.sep)[0] in skip and os.path.exists(os.path.join(root, cand)):
            return []  # in a skipped folder, and it's there
    if "YYYY" in r:  # a date placeholder (changes-YYYY-MM.md) points to every file that fits it
        pat = re.escape(r).replace("YYYY", r"\d{4}").replace("MM", r"\d\d").replace("DD", r"\d\d")
        dated = [f for f in allfiles if re.search(r"(^|/)" + pat + r"$", f)]
        if dated:
            return dated
    hits = [f for f in allfiles if f.endswith("/" + r) or ("/" not in r and os.path.basename(f) == r)]
    return hits or None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root"); ap.add_argument("--entry"); ap.add_argument("--names", default="")
    ap.add_argument("--arch"); ap.add_argument("--skip", default="archive")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    skip = {x.strip() for x in a.skip.split(",") if x.strip()} | {"node_modules"}
    allf = set(files(root, skip))
    archf = set(files(os.path.abspath(a.arch), skip)) if a.arch else set()
    # the architecture's starter and test brains are examples: a brain's own files (open-list.md,
    # mistake-log.md) must not count as found because a copy sits there
    global ARCH_ALL
    ARCH_ALL = archf  # a full path into them (setup/starter-brain/INDEX.md) still resolves
    archf = {x for x in archf if not x.startswith(("setup/starter-", "tests/test-brain/"))}
    text = {f: open(os.path.join(root, f), encoding="utf-8", errors="replace").read() for f in allf}
    arch_name = os.path.basename(os.path.abspath(a.arch)) if a.arch else ""
    dfs = data_folders(root, allf, text)
    found = 0
    print(f"Checked {len(allf)} files in {root}\n")

    print("## Over the size cap")
    n = 0
    for f in sorted(allf):
        if not f.endswith(".md") or "/docs/" in "/" + f:
            continue  # raw documents in docs/ folders are exempt
        b = os.path.basename(f).lower()
        if b.startswith("changes-") or b == "changes.md" or b.endswith("log.md"):
            continue  # logs (change logs included) are exempt
        if re.match(r"setup/[0-9]+-", f):
            continue  # setup prompts are pasted whole, so they aren't split
        if in_data(f, dfs):
            continue  # data folders are exempt
        w = len(text[f].split()); t = int(max(w * 1.3, len(text[f]) / 4))
        cap = AGENTS_TOKEN_CAP if os.path.basename(f).lower() == "agents.md" else ROUTER_TOKEN_CAP
        if is_router(f) and t > cap:
            print(f"- {f}: about {t} tokens (cap {cap})"); n += 1
        elif not is_router(f) and w > WORD_CAP:
            print(f"- {f}: {w} words (cap {WORD_CAP})"); n += 1
    print(f"({n})\n"); found += n

    print("## Broken references")
    graph, n = {}, 0
    for f in sorted(allf):
        graph[f] = set()
        if f.endswith(".py"):
            continue
        sure, maybe = refs(text[f])
        for r in maybe:  # backticks: counted only if they exist
            hit = resolve(root, f, r, allf, skip)
            if hit:
                graph[f].update(hit)
        for r, longer in sure.items():
            hit = next((h for h in (resolve(root, f, c, allf, skip) for c in longer) if h is not None), None)
            if hit is None and any(arch_ok(c, archf, arch_name) for c in longer):
                continue  # a longer form names an architecture file
            if hit is None:
                hit = resolve(root, f, r, allf, skip)
            if hit is not None:
                graph[f].update(hit)
            elif r.endswith("/") and ("/" not in r.rstrip("/") or arch_ok(r, archf, arch_name)):
                pass  # a one-word folder name ("docs/", "inbox/") is often generic, or it's in the architecture
            elif arch_ok(r, archf, arch_name) or "YYYY" in r:
                pass  # in the architecture, or a date placeholder
            else:
                print(f"- {f} -> {r}"); n += 1
    print(f"({n})\n"); found += n

    entry = a.entry or next((e for e in ("AGENTS.md", "00-INDEX.md", "INDEX.md") if e in allf), None)
    if entry:
        seen, stack = {entry}, [entry]
        while stack:
            for nxt in graph.get(stack.pop(), ()):
                if nxt not in seen:
                    seen.add(nxt); stack.append(nxt)
        orphans = sorted(f for f in allf if f not in seen and f.endswith((".md", ".csv"))
                         and "/inbox/" not in "/" + f  # inbox notes are found by listing the inbox
                         and not in_data(f, dfs))      # data folders are exempt
        print(f"## Not reachable from {entry} ({len(orphans)})")
        for f in orphans:
            print(f"- {f}")
        print(); found += len(orphans)

    names = [x.strip() for x in a.names.split(",") if x.strip()]
    if names:
        print("## Personal names found")
        n = 0
        for f in sorted(allf):
            for nm in names:
                if re.search(r"\b" + re.escape(nm) + r"\b", text[f], re.I):
                    print(f"- {f}: {nm}"); n += 1
        print(f"({n})"); found += n
    stray = sorted(os.path.relpath(os.path.join(d, f), root) for d, dirs, fs in os.walk(root)
                   if ".git" not in os.path.relpath(d, root).split(os.sep)
                   for f in fs if f in STRAY or f.startswith("._"))
    if stray:
        print(f"\n## Notice: stray system files, not counted ({len(stray)})")
        for f in stray:
            print(f"- {f}")
        print("Leave them out of anything you share or publish.")
    sys.exit(1 if found else 0)

if __name__ == "__main__":
    main()
