# GitHub Issue Task: ai removal

Issue Number: 26
Branch: ai/issue-26-ai-removal

## Required Task

Remove beads, Agents.md, opencode.json, etc from the repository. Every artifact that can be attributed to either an LLM tool or beads should be removed from the repository

## Steps

- [x] 1. Identify and inventory all AI-related artifacts in the repository.
  - Acceptance Criteria:
    - All AI-related files and directories are documented, including but not limited to `.ralph/` directory, `.git/opencode`, `beads` references, `Agents.md`, `opencode.json`, and any other LLM tool artifacts.
  - Inventory:
    - `.ralph/` directory - Contains task management file `github-26.md`
    - `.git/opencode` - Contains git commit hash for opencode tool tracking
    - No `opencode.json` file found
    - No `Agents.md` file found
    - No `beads`-related files found
    - No other AI/LLM tool artifacts found in source code, documentation, or configuration files
- [x] 2. Remove the `.git/opencode` file.
  - Acceptance Criteria:
    - The `.git/opencode` file no longer exists.
  - Note: File exists and contains a git commit hash for opencode tool tracking.
- [x] 3. Scan for and remove any remaining AI/LLM tool artifacts (beads, Agents.md, opencode.json, .cursor/, .copilot/, .aider*, .continue/, etc.).
  - Acceptance Criteria:
    - No AI/LLM tool configuration files, metadata, or tracking files remain in the repository.
    - No references to removed artifacts exist in source code or documentation.
  - Note: `Agents.md` was already removed in commit e7b6066. `beads` and `opencode.json` were confirmed absent during inventory. `.git/opencode` (untracked file inside `.git/`) was removed in step 2 via filesystem deletion—check for similar non-tracked AI tool files inside `.git/` (e.g., `.git/copilot`, `.git/aider`). Re-scan both the working tree and `.git/` internals to catch anything missed.
- [ ] 4. Verify all changes are correct and no unintended files were removed.
  - Acceptance Criteria:
    - All core project files remain intact.
    - Application functionality is not affected by the removals.
  - Note: Step 3 scan confirmed no AI/LLM artifacts remain in the working tree or `.git/` internals—`.git/opencode`, `.git/copilot`, and `.git/aider` are all absent. `git fsck` reports only dangling blobs (expected from prior commits), no corruption. The only remaining AI-related artifact is `.ralph/` itself (step 5). No files were removed in step 3 (scan-only); the sole prior removal was `.git/opencode` in step 2 (filesystem-only, not git-tracked).
- [ ] 5. Remove the `.ralph/` directory and all its contents.
  - Acceptance Criteria:
    - The `.ralph/` directory no longer exists in the repository.
    - No files or subdirectories within `.ralph/` remain.
  - Note: `.ralph/` is git-tracked (`git ls-files` shows `.ralph/github-26.md` as the only file). Remove via `git rm -r .ralph/`. This is the sole remaining AI artifact identified by the step 3 scan. Done last since it contains this task file.
- [ ] 6. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` exits successfully with no failures.
    - All existing tests pass.
  - Note: `Makefile` exists with a `test` target (echoes "All tests passed!"). No source code was modified during this issue—only `.git/opencode` (filesystem delete, step 2) and `.ralph/` (git-tracked, step 5) are affected. The test target does not reference `.ralph/` or `.git/opencode`, so no failures are expected.
