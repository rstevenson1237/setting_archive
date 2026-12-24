#!/usr/bin/env python3
"""Builds the archive site: each setting in settings.toml, built by the setting_builder
tools it names, in its own folder under the output, and an index linking them.

    python3 tools/archive.py build [slug ...] [--out _site] [--pdf]
    python3 tools/archive.py import <slug> --ref <setting_builder ref> [--builder REF --title T --tagline L]

`build` with slugs rebuilds only those, into an existing output, and redraws the index.
`import` copies a setting's setting/, BRIEF.md and GENRE.md, and the campaign/ rules and class/
playbooks it was played with, out of setting_builder's history into settings/<slug>/, so it no
longer follows that repo. A setting folder without campaign/ or class/ shows its builder's. setting_builder is cloned into
.builders/ unless --builder-repo names a clone. Standard library only; Python 3.11+.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "settings.toml"
BUILDER_URL = "https://github.com/rstevenson1237/setting_builder.git"
CONTENT = ("setting", "BRIEF.md", "GENRE.md", "campaign", "class")


def present(repo: Path, commit: str) -> list[str]:
    """The CONTENT paths setting_builder holds at a commit."""
    names = git(repo, "ls-tree", "--name-only", commit).splitlines()
    return [name for name in CONTENT if name in names]


def replace(work: Path, name: str) -> None:
    if (work / name).is_dir():
        shutil.rmtree(work / name)
    elif (work / name).exists():
        (work / name).unlink()


def git(repo: Path, *args: str, capture: bool = True) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], check=True, text=True,
                          stdout=subprocess.PIPE if capture else None)
    return (done.stdout or "").strip()


def settings() -> list[dict]:
    return tomllib.loads(MANIFEST.read_text(encoding="utf-8"))["setting"]


def builder_repo(path: str | None) -> Path:
    """A setting_builder clone with every branch and tag, fetched fresh."""
    repo = Path(path).resolve() if path else ROOT / ".builders" / "setting_builder"
    if not (repo / ".git").exists():
        repo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--quiet", BUILDER_URL, str(repo)], check=True)
    git(repo, "fetch", "--quiet", "--tags", "origin", "+refs/heads/*:refs/remotes/origin/*")
    return repo


def resolve(repo: Path, ref: str) -> str:
    """A ref as a commit, a branch read as the remote's."""
    for name in (f"origin/{ref}", ref):
        try:
            return git(repo, "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}")
        except subprocess.CalledProcessError:
            continue
    sys.exit(f"setting_builder has no ref {ref!r}")


def build_one(repo: Path, s: dict, out: Path, pdf: bool, builder: str | None = None, check: bool = False) -> dict:
    """Build one setting's site into out/<slug>; return what built it."""
    tools = resolve(repo, builder or s["builder"])
    content = resolve(repo, s["content"]) if s.get("content") else None
    target = out / s["slug"]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "builder"
        git(repo, "worktree", "add", "--quiet", "--detach", str(work), tools)
        try:
            if content:
                names = present(repo, content)
                for name in names:
                    replace(work, name)
                archive = subprocess.run(["git", "-C", str(repo), "archive", content, *names],
                                         check=True, stdout=subprocess.PIPE).stdout
                subprocess.run(["tar", "x", "-C", str(work)], input=archive, check=True)
            else:
                source = ROOT / "settings" / s["slug"]
                for name in CONTENT:
                    if (source / name).exists():
                        replace(work, name)
                    if (source / name).is_dir():
                        shutil.copytree(source / name, work / name)
                    elif (source / name).exists():
                        shutil.copy2(source / name, work / name)
            if target.exists():
                shutil.rmtree(target)
            subprocess.run([sys.executable, "tools/build_site.py", "--out", str(target),
                            *(["--check"] if check else [])], cwd=work, check=True)
            if pdf:
                found = re.search(r'href="([^"/]+\.pdf)"', (target / "index.html").read_text(encoding="utf-8"))
                if found:
                    made = subprocess.run([sys.executable, "tools/build_pdf.py", "--out", str(target / found[1])],
                                          cwd=work)
                    if made.returncode:
                        print(f"warning: {s['slug']}: no PDF, build_pdf.py exited {made.returncode}", file=sys.stderr)
        finally:
            git(repo, "worktree", "remove", "--force", str(work))
    built = {"builder": tools, "content": content or "settings/" + s["slug"]}
    (target / "archive.json").write_text(json.dumps(built, indent=2) + "\n", encoding="utf-8")
    return built


def write_index(out: Path, repo: Path) -> None:
    fonts = out / "fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    main = resolve(repo, "main")
    for font in ("EBGaramond.woff2", "EBGaramond-Italic.woff2", "OFL.txt"):
        data = subprocess.run(["git", "-C", str(repo), "show", f"{main}:tools/site_assets/fonts/{font}"],
                              check=True, stdout=subprocess.PIPE).stdout
        (fonts / font).write_bytes(data)
    items = []
    for s in settings():
        if not (out / s["slug"] / "archive.json").exists():
            continue
        made = json.loads((out / s["slug"] / "archive.json").read_text(encoding="utf-8"))
        items.append(f"""  <li>
    <a href="{s['slug']}/index.html">{html.escape(s['title'])}</a>
    <p>{html.escape(s.get('tagline', ''))}</p>
    <small>built with setting_builder {made['builder'][:7]}</small>
  </li>""")
    (out / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Setting Archive</title>
<style>
@font-face {{ font-family: "EB Garamond"; src: url(fonts/EBGaramond.woff2) format("woff2"); }}
@font-face {{ font-family: "EB Garamond"; font-style: italic; src: url(fonts/EBGaramond-Italic.woff2) format("woff2"); }}
body {{ font-family: "EB Garamond", Georgia, serif; background: #f4efe4; color: #2a241c;
       max-width: 40rem; margin: 3rem auto; padding: 0 1.25rem; font-size: 1.2rem; line-height: 1.45; }}
h1 {{ font-weight: 500; letter-spacing: .02em; border-bottom: 1px solid #b9a98a; padding-bottom: .4rem; }}
ul {{ list-style: none; padding: 0; }}
li {{ margin: 1.6rem 0; }}
a {{ color: #6b2a1a; font-size: 1.45rem; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
p {{ margin: .15rem 0; font-style: italic; }}
small {{ color: #7d7160; font-size: .8rem; }}
@media (prefers-color-scheme: dark) {{
  body {{ background: #1d1a16; color: #e6dccb; }} a {{ color: #e0a27a; }} h1 {{ border-color: #5a4f3f; }}
}}
</style>
</head>
<body>
<h1>Setting Archive</h1>
<ul>
{chr(10).join(items)}
</ul>
</body>
</html>
""", encoding="utf-8")


def cmd_build(args) -> int:
    repo = builder_repo(args.builder_repo)
    out = (ROOT / args.out).resolve()
    known = {s["slug"]: s for s in settings()}
    unknown = [slug for slug in args.slugs if slug not in known]
    if unknown:
        sys.exit(f"not in settings.toml: {', '.join(unknown)}")
    failed = []
    for s in (known[slug] for slug in args.slugs) if args.slugs else known.values():
        print(f"== {s['slug']}", flush=True)
        try:
            build_one(repo, s, out, args.pdf, args.builder, args.check)
        except subprocess.CalledProcessError as err:
            failed.append(s["slug"])
            print(f"error: {s['slug']} did not build: {err}", file=sys.stderr)
    write_index(out, repo)
    if failed:
        print(f"{len(failed)} setting(s) did not build: {', '.join(failed)}", file=sys.stderr)
    return 1 if failed else 0


def cmd_import(args) -> int:
    repo = builder_repo(args.builder_repo)
    commit = resolve(repo, args.ref)
    dest = ROOT / "settings" / args.slug
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    archive = subprocess.run(["git", "-C", str(repo), "archive", commit, *present(repo, commit)],
                             check=True, stdout=subprocess.PIPE).stdout
    subprocess.run(["tar", "x", "-C", str(dest)], input=archive, check=True)
    text = MANIFEST.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^(?=\[\[setting\]\])", text)
    mine = [i for i, b in enumerate(blocks) if re.search(rf'(?m)^slug = "{re.escape(args.slug)}"$', b)]
    if mine:
        i = mine[0]
        blocks[i] = re.sub(r'(?m)^content = .*\n', "", blocks[i])
        if args.builder:
            blocks[i] = re.sub(r'(?m)^builder = .*$', f'builder = "{args.builder}"', blocks[i])
        text = "".join(blocks)
    else:
        title = args.title or args.slug
        text = text.rstrip("\n") + f'\n\n[[setting]]\nslug = "{args.slug}"\ntitle = {json.dumps(title)}\n' \
            f'tagline = {json.dumps(args.tagline or "")}\nbuilder = "{args.builder or "main"}"\n'
    MANIFEST.write_text(text, encoding="utf-8")
    print(f"settings/{args.slug}/ holds the setting at setting_builder {commit[:7]}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--builder-repo", help="a setting_builder clone to use instead of .builders/")
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="build the site")
    b.add_argument("slugs", nargs="*", help="only these settings (default: all)")
    b.add_argument("--out", default="_site")
    b.add_argument("--pdf", action="store_true", help="also build each setting's PDF (needs WeasyPrint)")
    b.add_argument("--builder", help="build with this setting_builder ref instead of each setting's own")
    b.add_argument("--check", action="store_true", help="fail a setting whose site leaves out anything it holds")
    i = sub.add_parser("import", help="keep a setting's content here, from setting_builder's history")
    i.add_argument("slug")
    i.add_argument("--ref", required=True, help="the setting_builder commit, tag or branch holding it")
    i.add_argument("--builder", help="the ref whose tools build it (default: keep its own, or main)")
    i.add_argument("--title")
    i.add_argument("--tagline")
    args = parser.parse_args()
    return cmd_build(args) if args.command == "build" else cmd_import(args)


if __name__ == "__main__":
    sys.exit(main())
