---
name: Docs Continuous Improvement
on:
  workflow_dispatch:
  schedule: every 3 days
  skip-if-match:
    query: 'is:pr is:open head:automation/docs-continuous-improvement label:documentation label:automated-pr'
permissions:
  copilot-requests: write
  actions: read
  contents: read
timeout-minutes: 15
max-ai-credits: 25
model: sonnet
imports:
  - carlkidcrypto/shared-workflows/shared/docs-continuous-improvement-core.md@e81b0e5715f292f1345242a415aa4da1e4a95899
  - carlkidcrypto/shared-workflows/shared/pr-preflight-checklist.md@e81b0e5715f292f1345242a415aa4da1e4a95899
tools:
  github: false
  edit:
  bash: true
steps:
  - name: Pre-fetch and run docs audit
    run: |
      mkdir -p /tmp/gh-aw/agent
      if ! curl -fsSL --connect-timeout 10 --max-time 30 --retry 3 --retry-delay 2 --retry-max-time 90 --retry-all-errors \
        "https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/75599aad2a535029909b7e47909b9a53e7e028c3/scripts/audit_docs.py" \
        -o /tmp/gh-aw/agent/audit_docs.py; then
        rm -f /tmp/gh-aw/agent/audit_docs.py
        echo "Audit unavailable: failed to fetch audit_docs.py" > /tmp/gh-aw/agent/docs_audit.txt
      fi
      if [ -f /tmp/gh-aw/agent/audit_docs.py ]; then
        python3 /tmp/gh-aw/agent/audit_docs.py --source-dir ezsnmp_data_logger > /tmp/gh-aw/agent/docs_audit.txt 2>&1 || true
        if [ -d "sphinx_docs_build/source" ]; then
          python3 -c "import importlib.util, pathlib; spec=importlib.util.spec_from_file_location('audit_docs','/tmp/gh-aw/agent/audit_docs.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); root=pathlib.Path('sphinx_docs_build/source'); [print(f'{f}:{ln}: {desc}') for f in sorted(root.rglob('*.rst')) if f.is_file() for ln,_,desc,_ in m.audit_file(f)]" >> /tmp/gh-aw/agent/docs_audit.txt 2>&1 || true
        fi
      fi
---

# Documentation Continuous Improvement

Review and improve repository documentation gradually over time following the shared documentation continuous improvement core rules.

## Scope

Audit and improve:

- `README.rst`
- `docs/**`
- `sphinx_docs_build/source/**`
- `HOWTOAI.rst`
- inline docstrings in Python files under `ezsnmp_data_logger/**`
- C++ doc comments in `include/ezsnmp_data_logger/**` and `src/**`
- Software Requirements Specification in `sphinx_docs_build/source/software_requirements.rst`

## Repository-Specific Requirements

- **Software Requirements Specification Integrity**: If editing `sphinx_docs_build/source/software_requirements.rst`, strictly enforce a maximum line length of 80 characters per line and ensure each requirement block is separated by a blank line. Each requirement shall test exactly one feature or function.
- Avoid changing SWIG generated wrappers (`src/ezsnmp_data_logger_wrap.cxx`).

## Goals

- Fix typos, grammar, and broken wording.
- Fix inaccurate or misleading statements regarding SNMP polling, storage sinks, CLI flags, GUI operations, or multi-language bindings.
- Improve clarity where current text could cause user confusion.
- Add or correct missing/incorrect Python docstrings or C++ comments for public functions/classes.
- Keep edits small and focused each run (no massive rewrites).
- When opening the PR, consult the `pull-request-guide` skill.

## Pre-Computed Audit

- Read `/tmp/gh-aw/agent/docs_audit.txt` first (generated before the agent started). Never curl `raw.githubusercontent.com` or external URLs for `audit_docs.py` inside the sandbox.
- If `/tmp/gh-aw/agent/audit_docs.py` is present, re-run `python3 /tmp/gh-aw/agent/audit_docs.py --source-dir ezsnmp_data_logger` and scan `sphinx_docs_build/source/**/*.rst` via `audit_file()` (unpacking `ln, _, desc, _`) locally after edits to verify zero regressions.
- If `/tmp/gh-aw/agent/audit_docs.py` is unavailable (pre-fetch failed), do not attempt to download it; run targeted local validation on the modified files (RST/Sphinx syntax check, linter/formatter, or link/line-length check) instead.

## skill: `pull-request-guide`
---
description: Conventions and required body contents for documentation improvement PRs.
---

### Pull Request Output

When changes are made, create or update one PR:
- Branch: `automation/docs-continuous-improvement`
- Base: `main`
- Title style: `[docs-improvement] <short summary>`

PR body must include:
- Files updated
- Types of improvements (typos, clarifications, docstrings, etc.)
- Any follow-up documentation gaps discovered