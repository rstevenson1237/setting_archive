# Setting Archive

Every setting written with [setting_builder](https://github.com/rstevenson1237/setting_builder),
each on its own site in its own folder, and an index linking them. GitHub Pages serves it,
built by `.github/workflows/pages.yml` on every push to `main`, weekly, and on demand.

- `settings.toml` - the settings the archive hosts, and for each the setting_builder ref
  whose tools build its site (`builder`) and, for one still being written, the ref its
  content comes from (`content`).
- `settings/<slug>/` - a finished setting's `setting/`, `BRIEF.md` and `GENRE.md`, as it was
  when it left setting_builder. Edit it here; setting_builder no longer holds it.
- `tools/archive.py` - builds the site and imports a setting.

## Building

    python3 tools/archive.py build                  # every setting, into _site/
    python3 tools/archive.py build thornmarch       # one setting, into an existing _site/
    python3 tools/archive.py build --pdf            # with each setting's PDF (needs WeasyPrint)

It clones setting_builder into `.builders/` (or `--builder-repo <clone>`), builds each setting
in a worktree of its `builder` ref with its content laid over the top, and writes which
commit built it to `<slug>/archive.json`, which the index shows.

## Changing one thing at a time

- **One setting's content:** edit `settings/<slug>/`.
- **One setting's site:** change its `builder` - `main` for today's site, or a commit or
  tag to hold it on the tools it was last good with. A setting the newer tools can't read
  stays on an older ref until its content is brought up to date.
- **Every site on `main`:** a change to setting_builder reaches them at the next build.
- **The index:** `write_index` in `tools/archive.py`.

## Retiring the current setting

Before setting_builder's `setting/` is cleared for a new build, tag it and copy it here:

    git -C ../setting_builder tag setting-serpent-crown && git -C ../setting_builder push origin setting-serpent-crown
    python3 tools/archive.py import serpent-crown --ref setting-serpent-crown

`import` copies its content into `settings/<slug>/` and drops its `content` line, so it stops
following setting_builder. A new setting is added the same way, or as a `[[setting]]` entry
with `content = "main"` while it is being written.
