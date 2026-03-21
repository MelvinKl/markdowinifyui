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
- [ ] 2. Remove the .ralph directory and its contents.
  - Acceptance Criteria:
    - Directory `.ralph` and all its contents (currently only github-26.md) are deleted.
    - `git status` shows `.ralph/` as deleted.
- [ ] 3. Verify no other AI/LLM/beads-related artifacts remain.
  - Acceptance Criteria:
    - Search for files matching patterns: `*beads*`, `*opencode.json*`, `*agents*`, `*AI*`, `*LLM*` in *.md, *.json, *.yaml, *.yml files.
    - Verify no files or directories containing "beads", "opencode", "agent", "AI", or "LLM" tool artifacts exist.
    - Only standard project files remain (excluding node_modules, venv, .git, etc).
- [ ] 4. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` exits successfully.
    - No test failures or errors are reported.
