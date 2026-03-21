# GitHub Issue Task: ai removal

Issue Number: 26
Branch: ai/issue-26-ai-removal

## Required Task

Remove beads, Agents.md, opencode.json, etc from the repository. Every artifact that can be attributed to either an LLM tool or beads should be removed from the repository.

## Steps

- [x] 1. Search for beads-related files and artifacts in the repository.
  - Acceptance Criteria:
    - [x] Executed comprehensive search for files named with "beads" pattern
    - [x] Verified no beads-related files exist in the repository
    - [x] Documented search results showing no matches
  - Validation:
    - Glob search for **/*beads* returned no matches
    - Grep search found only third-party dependency references (node_modules, venv packages) with unrelated uses (emoji names, PDF processing, pronunciation dictionaries)
    - No beads-related artifacts in repository source code

- [x] 2. Search for Agents.md file in the repository.
  - Acceptance Criteria:
    - [x] Executed comprehensive search for Agents.md file using glob pattern **/Agents.md
    - [x] Verified Agents.md does not exist in the repository
    - [x] Documented search results showing no matches
  - Validation:
    - Glob search for **/Agents.md returned no matches
    - No Agents.md file exists in the repository

- [ ] 3. Search for opencode.json file in the repository.
  - Acceptance Criteria:
    - Executed comprehensive search for opencode.json file using glob pattern **/opencode.json (same methodology as Step 2 which used **/Agents.md)
    - Verified opencode.json does not exist in the repository
    - Documented search results showing no matches

- [ ] 4. Search for any references to beads, Agents.md, or opencode.json in the codebase.
  - Acceptance Criteria:
    - Searched all source code files (excluding node_modules and venv) for references to "beads"
    - Searched all source code files for references to "Agents.md" (note: Step 2 already confirmed Agents.md file does not exist)
    - Searched all source code files for references to "opencode.json"
    - Documented that no references exist in the codebase (following methodology from Step 1 which used grep excluding third-party dependencies)

- [ ] 5. Search for AI-related or LLM-related artifacts in configuration files.
  - Acceptance Criteria:
    - Checked package.json files for AI-related dependencies
    - Checked requirements.txt files for AI-related dependencies
    - Checked configuration files (yaml, yml, toml) for AI-related settings
    - Verified no AI-related artifacts in configuration files (note: third-party dependency references in node_modules and venv found in Step 1 were unrelated - emoji names, PDF processing, pronunciation dictionaries)

- [ ] 6. Search git history for any previously removed AI-related files.
  - Acceptance Criteria:
    - Checked git log for history of beads-related files
    - Checked git log for history of Agents.md
    - Checked git log for history of opencode.json
    - Documented findings from git history search (complementing Step 1's current state verification)

- [ ] 7. Verify the .gitignore file does not contain patterns for AI-related artifacts.
  - Acceptance Criteria:
    - Reviewed .gitignore file for beads-related patterns
    - Reviewed .gitignore file for Agents.md pattern
    - Reviewed .gitignore file for opencode.json pattern
    - Confirmed .gitignore is clean of AI-related patterns

- [ ] 8. Review documentation files for AI-related content.
  - Acceptance Criteria:
    - Checked all markdown documentation files for beads references
    - Checked all markdown documentation files for Agents.md references
    - Checked all markdown documentation files for opencode.json references
    - Verified documentation is free of AI-related artifacts (consistent with Step 1 findings of no beads-related artifacts in source code)

- [ ] 9. Review GitHub workflows for AI-related configurations.
  - Acceptance Criteria:
    - Examined all workflow files in .github/workflows/
    - Verified no AI tool integrations or configurations
    - Confirmed workflows are clean of beads or LLM references

- [ ] 10. Verify all Python dependencies are legitimate and not AI-related.
  - Acceptance Criteria:
    - Reviewed backend requirements.txt
    - Confirmed all dependencies are standard Flask/markitdown libraries
    - Verified no AI/LLM-related packages are present (aligning with Step 1's grep search which found only unrelated third-party package references)

- [ ] 11. Verify all JavaScript dependencies are legitimate and not AI-related.
  - Acceptance Criteria:
    - Reviewed frontend package.json
    - Confirmed all dependencies are standard React libraries
    - Verified no AI/LLM-related packages are present

- [ ] 12. Confirm the repository is clean of all AI-related artifacts.
  - Acceptance Criteria:
    - Comprehensive search confirms no beads files exist (validated by Step 1 glob search: **/*beads* returned no matches)
    - Comprehensive search confirms no Agents.md exists
    - Comprehensive search confirms no opencode.json exists
    - No references to these artifacts found anywhere in the codebase (following Step 1 grep methodology excluding node_modules and venv)
    - Documentation confirms repository is free of AI-related artifacts

- [ ] 13. Run `make test` and confirm it succeeds.
  - Acceptance Criteria:
    - `make test` executes without errors
    - All tests pass successfully
    - Repository is in a clean, working state
