---
name: Python Version Watcher

on:
  schedule:
    - cron: "0 9 1 * *"
  workflow_dispatch:
  skip-if-match:
    query: "is:pr is:open head:automation/python-version-watcher label:automated-pr"

permissions:
  actions: read
  contents: read
  copilot-requests: write

timeout-minutes: 15
max-ai-credits: 25

model: sonnet
imports:
  - carlkidcrypto/shared-workflows/shared/python-version-watcher-core.md@e3c8f17974d590acbc50a16212b2837510ea45ef
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@e3c8f17974d590acbc50a16212b2837510ea45ef
---

# Python Version Watcher

Monitor `https://devguide.python.org/versions/` for changes to actively supported Python versions (`bugfix`, `security`, `prerelease`) vs. `end-of-life` following the shared python-version-watcher core workflow.

## Repository Targets

- **`pyproject.toml`**:
  - `requires-python = ">={min}"` (e.g., `>=3.11`)
  - `[tool.black]` `target-version = ["pyXYZ", ...]`
  - `"Programming Language :: Python :: 3.x",` classifier lines (4-space indentation, ascending order)
- **CI workflow `python-version: [...]` matrix line**:
  - `.github/workflows/tests_python.yml`
- **PR target**: branch `automation/python-version-watcher`, base `main`, title `chore: sync supported Python versions`, commit message `chore: sync supported Python versions to devguide.python.org`.
