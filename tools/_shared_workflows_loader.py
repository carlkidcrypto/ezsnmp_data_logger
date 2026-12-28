#!/usr/bin/env python3
"""Shared loader for canonical scripts in carlkidcrypto/shared-workflows."""

from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path
from types import ModuleType

SHARED_WORKFLOWS_SHA = "f28e00b87100cb559f0d890f66eeca8c5e347b1c"
REPO_ROOT = Path(__file__).resolve().parent.parent
_RETRYABLE_HTTP_STATUS = frozenset({429, 500, 502, 503, 504})
_DOWNLOAD_MAX_ATTEMPTS = 5
_DOWNLOAD_INITIAL_DELAY_S = 1.0


def _download_script(
    url: str,
    *,
    max_attempts: int = _DOWNLOAD_MAX_ATTEMPTS,
    initial_delay: float = _DOWNLOAD_INITIAL_DELAY_S,
    timeout: float = 60.0,
) -> bytes:
    """Download *url* with exponential backoff on transient HTTP/network errors."""
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "ezsnmp_data_logger-shared-workflows-loader"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code not in _RETRYABLE_HTTP_STATUS or attempt == max_attempts:
                raise
            last_exc = exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if attempt == max_attempts:
                raise
            last_exc = exc
        time.sleep(initial_delay * (2 ** (attempt - 1)))
    if last_exc is not None:  # pragma: no cover - defensive
        raise last_exc
    raise RuntimeError(f"Failed to download shared script: {url}")  # pragma: no cover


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
    data = _download_script(raw_url)
    tmp = cache_dir / f".{script_name}.{os.getpid()}.tmp"
    try:
        tmp.write_bytes(data)
        tmp.replace(cached)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise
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
