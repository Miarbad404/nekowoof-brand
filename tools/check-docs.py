#!/usr/bin/env python3
"""NekoWoof vault check (standard library only).

Checks Markdown files for: broken relative links, [[wikilinks]], Git conflict markers, unknown status words in
DECISIONS.md, MEMORY.md length. Checks all text files for secret-looking strings. When the copy is on `main`, also
flags VALIDATED decisions removed or changed compared with the last synced version (category B).

Usage:
  python3 tools/check-docs.py            # whole vault
  python3 tools/check-docs.py --changed  # only files changed since the last commit (used by the Stop hook)
Exit code 0 = OK, 1 = problems found.
"""
import os
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SKIP_DIRS = {".git", ".obsidian", ".trash", "node_modules", "__pycache__"}
TEXT_EXT = {".md", ".txt", ".py", ".json", ".css", ".svg", ".yml", ".yaml", ".toml", ".html", ".js", ".sh", ".example"}
STATUSES = {"VALIDATED", "PROPOSED", "PENDING", "FUTURE", "BLOCKED", "COMPLETED"}
MEMORY_MAX_LINES = 150
SELF = os.path.abspath(__file__)

# Secret patterns (kept split so this file does not match itself).
SECRET_PATTERNS = [
    ("GitHub token", r"gh" + r"[pousr]_[A-Za-z0-9]{30,}"),
    ("GitHub fine-grained token", r"github" + r"_pat_[A-Za-z0-9_]{20,}"),
    ("Anthropic key", r"sk-" + r"ant-[A-Za-z0-9_\-]{20,}"),
    ("AWS key", r"AK" + r"IA[0-9A-Z]{16}"),
    ("Shopify token", r"shp" + r"(at|ss|ca|pa)_[a-fA-F0-9]{32}"),
    ("Slack token", r"xox" + r"[abpr]-[A-Za-z0-9-]{10,}"),
    ("Private key", r"-----BEGIN [A-Z ]*PRIVATE " + r"KEY-----"),
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
WIKI_RE = re.compile(r"\[\[[^\]]+\]\]")
FENCE_RE = re.compile(r"^(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
STATUS_RE = re.compile(r"^\s*-\s+\*\*([A-Z]+)\*\*")
VALIDATED_RE = re.compile(r"^- \*\*VALIDATED\*\*.*$", re.M)


def git(*args):
    try:
        r = subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, timeout=20)
        return r.stdout if r.returncode == 0 else None
    except Exception:
        return None


def all_files():
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            yield os.path.join(d, f)


def changed_files():
    out = set()
    for args in (("diff", "--name-only", "HEAD"), ("ls-files", "--others", "--exclude-standard")):
        res = git(*args)
        if res:
            out.update(os.path.join(ROOT, line) for line in res.splitlines() if line.strip())
    return [p for p in out if os.path.isfile(p)]


def strip_code(text):
    """Remove fenced blocks and inline code so examples are not checked."""
    lines, out, fenced = text.split("\n"), [], False
    for line in lines:
        if FENCE_RE.match(line.strip()):
            fenced = not fenced
            out.append("")
            continue
        out.append("" if fenced else INLINE_CODE_RE.sub("", line))
    return out


def check_markdown(path, problems):
    rel = os.path.relpath(path, ROOT)
    try:
        text = open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        return
    in_template = rel.replace("\\", "/").startswith("00-management/templates/")
    for n, line in enumerate(strip_code(text), 1):
        if line.startswith("<<<<<<< ") or line.startswith(">>>>>>> "):
            problems.append(f"{rel}:{n}: Git conflict marker — resolve the conflict")
        if WIKI_RE.search(line):
            problems.append(f"{rel}:{n}: [[wikilink]] — use a Markdown relative link")
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z]+:", target) or target.startswith("#") or in_template:
                continue
            target = unquote(target.split("#")[0])
            if not target:
                continue
            dest = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(dest):
                problems.append(f"{rel}:{n}: broken link → {target}")
    if rel.replace("\\", "/") == "00-management/DECISIONS.md":
        for n, line in enumerate(text.split("\n"), 1):
            m = STATUS_RE.match(line)
            if m and m.group(1) not in STATUSES:
                problems.append(f"{rel}:{n}: unknown status {m.group(1)}")
    if rel.replace("\\", "/") == "00-management/memory/MEMORY.md":
        count = text.count("\n") + 1
        if count > MEMORY_MAX_LINES:
            problems.append(f"{rel}: {count} lines (max {MEMORY_MAX_LINES}) — consolidate the index")


def check_secrets(path, problems):
    if os.path.abspath(path) == SELF:
        return
    ext = os.path.splitext(path)[1].lower()
    if ext not in TEXT_EXT and os.path.basename(path) not in {".gitignore", ".gitattributes"}:
        return
    try:
        text = open(path, encoding="utf-8").read()
    except (UnicodeDecodeError, OSError):
        return
    for name, pattern in SECRET_PATTERNS:
        if re.search(pattern, text):
            problems.append(f"{os.path.relpath(path, ROOT)}: looks like a secret ({name}) — remove it, never commit it")


def check_validated(problems):
    """On main, a VALIDATED entry may not disappear or change (category B)."""
    branch = (git("rev-parse", "--abbrev-ref", "HEAD") or "").strip()
    if branch != "main":
        return
    ref = "origin/main" if git("rev-parse", "--verify", "--quiet", "origin/main") else "HEAD"
    before = git("show", f"{ref}:00-management/DECISIONS.md")
    path = os.path.join(ROOT, "00-management", "DECISIONS.md")
    if before is None or not os.path.exists(path):
        return
    now = open(path, encoding="utf-8").read()
    current = set(VALIDATED_RE.findall(now))
    for line in VALIDATED_RE.findall(before):
        if line not in current:
            problems.append("00-management/DECISIONS.md: a VALIDATED decision was changed or removed on main "
                            f"(category B, needs a pull request): {line[:90]}…")


def main():
    only_changed = "--changed" in sys.argv
    files = changed_files() if only_changed else list(all_files())
    problems = []
    for p in files:
        if any(part in SKIP_DIRS for part in os.path.relpath(p, ROOT).split(os.sep)):
            continue
        if p.endswith(".md"):
            check_markdown(p, problems)
        check_secrets(p, problems)
    check_validated(problems)
    if problems:
        print("Vault check: problems found")
        for pr in problems:
            print(" - " + pr)
        return 1
    print(f"Vault check: OK ({len(files)} files checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
