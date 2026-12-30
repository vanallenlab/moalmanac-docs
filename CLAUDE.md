# CLAUDE.md

Documentation and news site for [Molecular Oncology Almanac](https://moalmanac.org), built with [Zensical](https://zensical.org) from `mkdocs.yml` and `docs/`. Every push to `main` deploys to [docs.moalmanac.org](https://docs.moalmanac.org). See [README.md](README.md) for installation and details of the scripts.

## Environment

Python 3.14, in the Conda environment `moalmanac-docs`; the system `python3` may not have Zensical. `requirements.txt` has what the site build needs, and `requirements-dev.txt` adds what `utils/plot_database_size.py` and `utils/screenshot_post_preview.py` need.

## Commands

Generate the reference and algorithm pages from the submodules before building or previewing:

```bash
python utils/generate_schema_pages.py
python utils/generate_api_pages.py
python utils/copy_algorithm_pages.py
```

Build as CI does, or preview at <http://localhost:8000>:

```bash
zensical build --clean --strict
zensical serve
```

CI runs each of the three scripts with `--check`, which fails if the committed `nav` in `mkdocs.yml` is out of date. There are no tests; a clean strict build is the check.

## Do not edit

- `external/`: submodules of moalmanac-db, moalmanac-api, moalmanac, and moalmanac-browser. Make changes in those repositories, then update the pinned commit here.
- Generated pages, which git ignores: `docs/database/schemas/referenced/`, `docs/database/schemas/dereferenced/`, `docs/api/reference/`, and `docs/algorithm/description-of-{inputs,outputs}.md`. Edit the script in `utils/` instead, or, for the algorithm pages, the algorithm repository.
- `mkdocs.yml`, between the `# BEGIN generated ... nav` and `# END generated ... nav` comments. The scripts rewrite those lines.

## News posts

Posts are `docs/news/posts/YYYY-MM-DD-<name>.md`, with front matter:

```yaml
---
title: Database release
date: 2026-12-21
categories:
- Database
- Release
slug: 2026-12-21-database-release
---
```

Use the existing categories: `Algorithm`, `Announcement`, `Annual newsletters`, `Database`, and `Release`. Put `<!-- more -->` after the introduction. The text above it is the excerpt shown on the News page and in social media images.

## Git

Do not commit or push; leave changes for the user to review and commit. Branches are named `YYYY-MM-DD-topic`.

## Skills

- `update-submodules`: move the `external/` submodules to their latest commits.
- `social-screenshot`: make an image of a news post to share on social media.
