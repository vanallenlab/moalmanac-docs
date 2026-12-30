---
name: update-submodules
description: Move all of the external/ git submodules (moalmanac-db, moalmanac-api, moalmanac, moalmanac-browser) to the latest commit on their default branches, regenerate the pages built from them, and check the site still builds. Use when asked to update, bump, sync, or refresh the submodules or external repositories in this repository.
---

# Update submodules

Update every submodule under `external/`, then make sure the site still builds. Run all commands from the repository root, with the `moalmanac-docs` environment's Python and Zensical. Do not commit, and do not edit files inside `external/`.

## 1. Check for local changes

```bash
git status --short
git submodule foreach 'git status --short'
```

If `external/`, `mkdocs.yml`, or any file inside a submodule is already modified, stop and ask. Changes elsewhere can stay.

## 2. Record the current pins

```bash
git submodule status
```

Keep these commits for the report.

## 3. Update

```bash
git submodule update --init
git submodule update --remote
git submodule status
```

The clones are shallow, so do not rely on `git log` inside a submodule. If no commit changed, say the submodules are already up to date and stop.

## 4. Regenerate pages and navigation

```bash
python utils/generate_schema_pages.py
python utils/generate_api_pages.py
python utils/copy_algorithm_pages.py
```

These also rewrite the generated parts of `nav` in `mkdocs.yml`.

## 5. Build

```bash
zensical build --clean --strict
```

If a script or the build fails, report the error and which submodule caused it. The fix belongs in `utils/`, the site's pages, or the upstream repository, so ask before changing anything.

## 6. Report

For each submodule that moved:

- The old and new commits, and for `external/db` the release tag, if the new commit has one:

  ```bash
  git ls-remote --tags https://github.com/vanallenlab/moalmanac-db | grep <new commit>
  ```

- What changed upstream, summarized from the commit subjects:

  ```bash
  gh api repos/vanallenlab/<repository>/compare/<old>...<new> --jq '.commits[].commit.message | split("\n")[0]'
  ```

  The repositories are `moalmanac-db`, `moalmanac-api`, `moalmanac` (`external/algorithm`), and `moalmanac-browser`.

Also list the pages that `git diff mkdocs.yml` shows were added, removed, or renamed, and search `docs/` for links to any that were removed or renamed.

## 7. Hand off

Leave the changes uncommitted. The submodule updates and any `mkdocs.yml` change belong in the same commit, since CI checks that `nav` matches the pinned commits. Suggest a commit message, such as "Updated submodules".
