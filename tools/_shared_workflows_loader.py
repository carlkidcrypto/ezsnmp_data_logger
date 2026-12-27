#!/usr/bin/env python3
"""Shared loader for canonical scripts in carlkidcrypto/shared-workflows."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from types import ModuleType

SHARED_WORKFLOWS_SHA = "e81b0e5715f292f1345242a415aa4da1e4a95899"
REPO_ROOT = Path(__file__).resolve().parent.parent


def resolve_shared_script(
    script_name: str,
    *,
    sha: str = SHARED_WORKFLOWS_SHA,
    repo_root: Path = REPO_ROOT,
) -> Path:
    """Resolve a canonical shared-workflows script locally or fetch and cache it."""
    local = repo_root.parent / "shared-workflows" / "scripts" / script_name
    if local.is_file():
        return local

    cache_dir = Path(tempfile.gettempdir()) / "carlkidcrypto-shared-workflows" / sha
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / script_name
    if cached.is_file() and cached.stat().st_size > 0:
        return cached

    raw_url = (
        f"https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/"
        f"{sha}/scripts/{script_name}"
    )
    tmp = cache_dir / f".{script_name}.tmp"
    curl_bin = shutil.which("curl")
    if curl_bin:
        res = subprocess.run(
            [
                curl_bin,
                "--proto",
                "=https",
                "-fsSL",
                "--retry",
                "3",
                "--retry-delay",
                "2",
                "-o",
                str(tmp),
                raw_url,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and tmp.is_file() and tmp.stat().st_size > 0:
            tmp.replace(cached)
            return cached

    with urllib.request.urlopen(raw_url, timeout=60) as resp:
        tmp.write_bytes(resp.read())
    tmp.replace(cached)
    return cached


def load_shared_script(
    script_name: str,
    *,
    sha: str = SHARED_WORKFLOWS_SHA,
    repo_root: Path = REPO_ROOT,
) -> ModuleType:
    """Load and cache a canonical script module from carlkidcrypto/shared-workflows."""
    stem = Path(script_name).stem
    mod_name = f"_shared_workflows_{stem}"
    if mod_name in sys.modules:
        return sys.modules[mod_name]

    script_path = resolve_shared_script(script_name, sha=sha, repo_root=repo_root)
    spec = importlib.util.spec_from_file_location(mod_name, script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load canonical script: {script_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module
