---
name: version-r-history
description: >-
  Reconstruct linear Git commit history from legacy versioned R files matching
  [basename][ _]v[0-9]+.R using original file timestamps while keeping all
  versioned originals intact. Use when the user asks to convert versioned R
  scripts into Git history.
---

# Reconstruct Git History from Versioned R Files

Companion guide: `prompts/github.md` in `DocumentTools`.

## Safety Rules

- **Never delete or overwrite** the original versioned files (`*_v1.R`, `*_v2.R`, etc.).
- **Ignore singleton versioned files** (e.g., a lone `source_v2.R` with no other versions in the set).
- **Confirm before committing**: Present the discovered file sets, version order, and original timestamps to the user and get explicit approval before executing `git commit` commands (and never run `git push`).

## Steps

1. **Sync & Discover**:
   - Verify the working directory is a Git repository and ensure `git pull` has been run first (`git status`).
   - Locate sets of files matching `[basename][ _]v[0-9]+.R$` sharing the same `[basename]`.
2. **Initialize `v1` for Each Set**:
   - If no `v1` file exists but `[basename].R` does, copy `[basename].R` to `[basename]_v1.R` (or `[basename] v1.R` matching the set's naming style).
   - If `v1` already exists, prepare to copy `v1` onto `[basename].R` as the first commit.
3. **Build Ordered Commit Sequence**:
   - For each version `vN` (`N = 1, 2, 3, ...`) in ascending order:
     - Copy `vN` to `[basename].R`.
     - Stage and commit `[basename].R` with message `vN` and both `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` set to the `vN` file's original creation/modification timestamp.

## Verification

- Run `git log --stat -- [basename].R` to confirm commits appear in `v1 → vN` order with original dates and all `*_v*.R` files remain untouched.
