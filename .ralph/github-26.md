# GitHub Issue Task: ai removal

Issue Number: 26
Branch: ai/issue-26-ai-removal

## Required Task

Remove beads, Agents.md, opencode.json, etc from the repository. Every artifact that can be attributed to either an LLM tool or beads should be removed from the repository

## Steps

- [x] 1. Remove the Agents.md file from the repository root.
  - Acceptance Criteria:
    - File `agents.md` is deleted from the repository root.
    - `git status` shows `agents.md` as deleted.
- [x] 2. Remove the `opencode` file from the `.git/` directory.
  - Acceptance Criteria:
    - File `.git/opencode` is deleted.
    - This is an LLM tool artifact left by the `opencode` tool in git metadata.
- [ ] 3. Remove the `.ralph` directory and its contents.
  - Acceptance Criteria:
    - Directory `.ralph` and all its contents are deleted. Currently contains only `github-26.md` (this task file).
    - `git status` shows `.ralph/github-26.md` as deleted.
  - Note: This step should be performed last among deletions, since this file tracks the remaining work. The `.ralph/` directory is itself an LLM tool artifact (used by the Ralph AI assistant for issue tracking).
- [ ] 4. Verify no other AI/LLM/beads-related artifacts remain.
  - Acceptance Criteria:
    - Search for files matching patterns: `*beads*`, `*opencode*`, `*agents*`, `*.cursor*`, `*.aider*`, `*.continue*`, `*.claude*`, `opencode.json` across the repository (including hidden files, excluding `.git/` internals).
    - Verify no files or directories containing LLM tool artifacts exist.
    - Only standard project files remain.
  - Note: `agents.js` files in `frontend/node_modules/caniuse-lite/` are legitimate npm dependencies (browser agent data), not LLM artifacts — these should be ignored. Step 2 confirmed that LLM tools may leave artifacts in non-obvious locations such as `.git/` metadata; verify `.git/opencode` remains deleted and no similar files (e.g., `.git/claude`, `.git/aider`) have appeared.
- [ ] 5. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` exits successfully (currently a no-op stub that echoes "All tests passed!").
    - No test failures or errors are reported.
  - Note: The root `Makefile` `test` target is a placeholder with no real test execution. Confirm it still exits 0 after all artifact removals.
