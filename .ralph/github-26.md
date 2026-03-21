# GitHub Issue Task: ai removal

Issue Number: 26
Branch: ai/issue-26-ai-removal

## Required Task

Remove beads, Agents.md, opencode.json, etc from the repository. Every artifact that can be attributed to either an LLM tool or beads should be removed from the repository

## Steps

- [x] 1. Inventory all AI/LLM tool artifacts in the repository working tree and `.git/` internals.
  - Acceptance Criteria:
    - A scan checks for the following file/directory patterns: `Agents.md`, `opencode.json`, `.beads*`, `.cursor/`, `.copilot/`, `.aider*`, `.continue/`, `.ralph/`, `CLAUDE.md`, `.claude/`, `.windsurf*`, `.bolt*`, `.v0*`, `.codeium*`, `.tabnine*`, `.kite*`, `.sourcegraph*`, `.cody*`.
    - `.git/` is checked for non-standard files such as `.git/opencode`.
    - A complete list of found artifacts is produced before any deletion begins.

- [ ] 2. Remove all identified tracked AI/LLM artifacts from the repository.
  - Acceptance Criteria:
    - `Agents.md` is deleted from the working tree and staged for commit (if it exists).
    - `.git/opencode` is deleted from the `.git/` directory (if it exists).
    - Any other tracked AI artifacts found in step 1 are deleted and staged.
    - `git status` shows the deletions staged with no unexpected changes.
  - Inventory Findings:
    - `.git/opencode` exists and contains a git commit hash used by the opencode tool. Delete with `rm .git/opencode`.
    - `Agents.md` was not found in the working tree or `git ls-files` — no action needed.
    - `opencode.json` was not found — no action needed.
    - No other tracked AI artifacts found (`git ls-files` contains no matches for `.beads*`, `.cursor/`, `.copilot/`, `.aider*`, `.continue/`, `CLAUDE.md`, `.claude/`, `.windsurf*`, `.bolt*`, `.v0*`, `.codeium*`, `.tabnine*`, `.kite*`, `.sourcegraph*`, `.cody*`).

- [ ] 3. Remove all untracked AI/LLM artifacts from the working tree.
  - Acceptance Criteria:
    - The `.ralph/` directory and all its contents are deleted from the filesystem.
    - Any other untracked AI tool directories or files found in step 1 are deleted.
    - `git status` shows no untracked AI artifact directories or files.
  - Inventory Findings:
    - `.ralph/` is the only untracked AI artifact (`git status` shows `?? .ralph/`). It contains a single file: `github-26.md` (this task file). Remove last since it tracks this issue.
    - No other untracked AI tool directories or files were found in the working tree.

- [ ] 4. Update `.gitignore` to prevent re-introduction of AI/LLM tool artifacts.
  - Acceptance Criteria:
    - `.gitignore` contains entries for at least: `.ralph/`, `.cursor/`, `.copilot/`, `.aider*`, `.continue/`, `.beads*`, `Agents.md`, `opencode.json`, `CLAUDE.md`, `.claude/`, `.windsurf*`, `.bolt*`, `.v0*`, `.codeium*`, `.tabnine*`, `.kite*`, `.sourcegraph*`, `.cody*`.
    - The new entries are grouped under a clear comment (e.g., `# AI/LLM tool artifacts`).
    - Existing `.gitignore` entries are preserved unchanged.
  - Inventory Findings:
    - Current `.gitignore` has no AI/LLM tool entries. It contains only standard entries: `node_modules/`, `dist/`, `build/`, `.env`, `.env.local`, `*.log`, `.DS_Store`, `__pycache__/`, `*.pyc`, `.coverage`, `coverage/`.
    - Append all 17 patterns from the acceptance criteria as a new block at the end of the file.

- [ ] 5. Verify no references to removed AI artifacts remain in source code or configuration.
  - Acceptance Criteria:
    - A case-insensitive grep for `beads`, `opencode`, and `Agents.md` across all source files returns zero matches (excluding `.gitignore` and `.ralph/`).
    - GitHub workflow files (`.github/workflows/*.yml`) contain no references to removed artifacts.
    - `Makefile` contains no references to removed artifacts.
  - Inventory Findings:
    - Tracked files to scan: `.github/workflows/docker.yml`, `.github/workflows/test.yml`, `Makefile`, plus all source files under `backend/` and `frontend/src/`.
    - The only artifacts that ever existed were `.git/opencode` and `.ralph/` — neither was referenced in source code. Grep should confirm zero matches but run the scan to be thorough.

- [ ] 6. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` exits with code 0.
    - No test failures or errors are reported in the output.
  - Inventory Findings:
    - `Makefile` exists with a `test` target. No source code is being modified in this issue — only `.git/opencode` (filesystem delete) and `.ralph/` (untracked directory delete) plus `.gitignore` (append-only). No test failures expected.
