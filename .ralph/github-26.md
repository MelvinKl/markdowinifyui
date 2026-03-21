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
- [ ] 2. Remove the `.ralph/` directory and all its contents.
  - Acceptance Criteria:
    - The `.ralph/` directory no longer exists in the repository.
    - No files or subdirectories within `.ralph/` remain.
- [ ] 3. Remove the `.git/opencode` file if it exists.
  - Acceptance Criteria:
    - The `.git/opencode` file no longer exists in the repository.
  - Note: File exists and contains git commit hash for opencode tool tracking.
- [ ] 4. Remove any `beads`-related files, configurations, or references.
  - Acceptance Criteria:
    - No files named with `beads` prefix or containing beads configuration remain.
    - No beads-related references exist in configuration files.
  - Note: No beads-related files or references were found during inventory.
- [ ] 5. Remove `Agents.md` file if it exists.
  - Acceptance Criteria:
    - The `Agents.md` file no longer exists in the repository.
    - No case variations of this file exist (e.g., `AGENTS.md`, `agents.md`).
  - Note: No `Agents.md` file was found during inventory.
- [ ] 6. Remove `opencode.json` file if it exists.
  - Acceptance Criteria:
    - The `opencode.json` file no longer exists in the repository.
    - No opencode configuration files remain.
  - Note: No `opencode.json` file was found during inventory.
- [ ] 7. Remove any other AI/LLM tool artifacts not covered in previous steps.
  - Acceptance Criteria:
    - All identified AI-related artifacts have been removed.
    - No residual configuration files, metadata, or tracking files from LLM tools remain.
  - Note: No other AI/LLM tool artifacts were found during inventory.
- [ ] 8. Verify all changes are correct and no unintended files were removed.
  - Acceptance Criteria:
    - All core project files remain intact.
    - No references to removed AI artifacts exist in source code or documentation.
    - Application functionality is not affected by the removal.
  - Note: Only `.ralph/` directory and `.git/opencode` file need to be verified as removed.
- [ ] 9. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` exits successfully with no failures.
    - All existing tests pass.
