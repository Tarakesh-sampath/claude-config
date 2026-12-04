---
name: git-commit
description: Commit, push, or create a repository for Tarakesh's work. Use for "commit", "push", "make a git repo", "save the change in git", committing code before a training run, and ISSUES.md fixes. Commit only on request and only the files of the named change.
---

# git-commit

## Rules
- Commit only when Tarakesh asks. One commit request covers one change; for
  the next change, wait again.
- If Tarakesh tests a change in the running app first: build, restart what
  needs it, give a short list of what to check, keep the message drafted, and
  commit on Tarakesh's word.
- Before any training run: ask Tarakesh to commit the code that the run uses.
- New GitHub repositories are private.
- `ISSUES.md` fix: message `fix:<number>:<short description>`; remove the fixed
  entry from `ISSUES.md`.
- Use the global git identity as-is.

## Steps
1. `git status` and `git diff --stat`. Find edits that Tarakesh made; never
   overwrite or revert them.
2. Group the changed files by purpose. Select only the files of the named
   change (for a run: the files that the run depends on). Leave out smoke
   configs, other experiments, logs, outputs, and checkpoints.
3. Show the file list and the message. Commit on "go", or at once when the
   request already named the scope.
4. Push only when asked. Never force-push unless asked.
5. Report the commit hash, branch, files, and what stays uncommitted.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
