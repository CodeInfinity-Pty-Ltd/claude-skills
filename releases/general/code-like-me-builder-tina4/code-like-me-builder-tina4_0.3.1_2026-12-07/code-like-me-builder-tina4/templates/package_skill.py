#!/usr/bin/env python3
"""
Package a skill release folder into a valid upload zip, and verify it.

Usage:
    python tools/package_skill.py releases/code-like-me_1.3.0_2026-11-29

Why this exists: Windows PowerShell 5.1 `Compress-Archive` writes ZIP entries with
BACKSLASH path separators, which violates the ZIP spec. claude.ai's skill uploader
can't parse those archives — it reports the skill with "No description found" or as
corrupt. This builds a spec-correct zip (forward slashes) with Python's zipfile and
verifies it reads back before anyone uploads it. NEVER use Compress-Archive for this.

Layout expected: the release folder contains exactly one skill directory
(e.g. `code-like-me/`) holding SKILL.md + references/, plus the release README.md.
The zip places SKILL.md and references/ at the ZIP ROOT (no wrapping folder) — that
is what claude.ai's uploader reads the name and description from; a nested
`skill-name/SKILL.md` makes it report "No description found". The zip is written next
to the folder as `<skill-name>.zip`.
"""
import os
import re
import sys
import zipfile


def find_skill_dir(release_dir: str) -> str:
    """Return the single skill subdirectory inside the release folder."""
    subdirs = [d for d in os.listdir(release_dir)
               if os.path.isdir(os.path.join(release_dir, d))]
    if len(subdirs) != 1:
        raise SystemExit(f"Expected exactly one skill directory in {release_dir}, found: {subdirs}")
    return subdirs[0]


def build_and_verify(release_dir: str) -> str:
    skill_name = find_skill_dir(release_dir)
    root = os.path.join(release_dir, skill_name)
    out = os.path.join(release_dir, f"{skill_name}.zip")
    if os.path.exists(out):
        os.remove(out)

    files = sorted(
        os.path.join(dp, fn)
        for dp, _, fns in os.walk(root)
        for fn in fns
    )
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            arc = os.path.relpath(f, root).replace(os.sep, "/")  # root-relative, forward slashes
            z.write(f, arc)

    # Verify
    with zipfile.ZipFile(out) as z:
        if z.testzip() is not None:
            raise SystemExit("ZIP failed integrity check")
        names = z.namelist()
        if any(chr(92) in n for n in names):
            raise SystemExit("ZIP contains backslash separators — invalid")
        if "SKILL.md" not in names:
            raise SystemExit("SKILL.md not found at zip root")
        # Normalise line endings: a CRLF checkout (git autocrlf on Windows) would
        # otherwise leave '\r' before every '\n' and break the '^---\n' frontmatter match.
        skill = z.read("SKILL.md").decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")

    fm = re.search(r"^---\n(.*?)\n---", skill, re.S)
    if not fm:
        raise SystemExit("SKILL.md has no YAML frontmatter")
    fm = fm.group(1)
    for key in ("name", "description"):
        if not re.search(rf"^{key}:\s*\S", fm, re.M):
            raise SystemExit(f"SKILL.md frontmatter missing '{key}'")

    # Guard the frontmatter description against chars claude.ai's uploader can't parse.
    # A '#' (YAML comment) or ': ' breaks an UNQUOTED value -> the UI reports "No description
    # found". Inside matching quotes YAML reads them literally, so only flag them when the
    # value is unquoted.
    desc = re.search(r"^description:\s*(.*)$", fm, re.M).group(1)
    desc_value = desc.strip()
    quoted = (len(desc_value) >= 2 and desc_value[0] == desc_value[-1]
              and desc_value[0] in ("'", '"'))
    desc_text = desc_value[1:-1] if quoted else desc_value
    if not quoted:
        fatal = [c for c in ("#", ": ") if c in desc_value]
        if fatal:
            raise SystemExit(
                f"Description contains upload-hostile chars {fatal} — claude.ai will report "
                "'No description found'. Rewrite it as plain, YAML-safe text, or quote the value."
            )
    if len(desc_text) > 1024:
        raise SystemExit(
            f"Description is {len(desc_text)} chars — claude.ai caps it at 1024 and rejects the "
            "upload. Trim it, keeping the trigger phrases and the exclusions."
        )
    # Backticks are the one unproven-but-suspicious case; braces and em-dashes upload fine.
    if chr(96) in desc_text:
        print("    WARNING  description contains backticks; plain text is safest")

    ver = re.search(r"^version:\s*(.*)$", fm, re.M)
    name = re.search(r"^name:\s*(.*)$", fm, re.M).group(1)
    print(f"OK  {out}")
    print(f"    entries   : {len(names)} (forward-slash, integrity verified)")
    print(f"    name      : {name}")
    print(f"    version   : {ver.group(1) if ver else '(none)'}")
    print(f"    size      : {os.path.getsize(out)} bytes")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tools/package_skill.py <release-folder>")
    build_and_verify(sys.argv[1])
