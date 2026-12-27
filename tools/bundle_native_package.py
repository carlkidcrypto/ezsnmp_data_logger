#!/usr/bin/env python3
"""Thin shim delegating native library bundling to carlkidcrypto/shared-workflows."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from types import ModuleType
from typing import Any

_SHARED_WORKFLOWS_SHA = "e81b0e5715f292f1345242a415aa4da1e4a95899"
_SCRIPT_NAME = "bundle_native_package.py"
_DEFAULT_PROJECT = "ezsnmp_data_logger"
_RAW_URL = (
    f"https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/"
    f"{_SHARED_WORKFLOWS_SHA}/scripts/{_SCRIPT_NAME}"
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def _resolve_canonical_script() -> Path:
    local = REPO_ROOT.parent / "shared-workflows" / "scripts" / _SCRIPT_NAME
    if local.is_file():
        return local
    cache_dir = (
        Path(tempfile.gettempdir()) / "carlkidcrypto-shared-workflows" / _SHARED_WORKFLOWS_SHA
    )
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / _SCRIPT_NAME
    if cached.is_file() and cached.stat().st_size > 0:
        return cached
    tmp = cache_dir / f".{_SCRIPT_NAME}.tmp"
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
                _RAW_URL,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and tmp.is_file() and tmp.stat().st_size > 0:
            tmp.replace(cached)
            return cached
    with urllib.request.urlopen(_RAW_URL, timeout=60) as resp:
        tmp.write_bytes(resp.read())
    tmp.replace(cached)
    return cached


def _load_canonical() -> ModuleType:
    mod_name = "_shared_workflows_bundle_native_package"
    if mod_name in sys.modules:
        return sys.modules[mod_name]
    script_path = _resolve_canonical_script()
    spec = importlib.util.spec_from_file_location(mod_name, script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load canonical script: {script_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


_canonical = _load_canonical()

_bundle_linux = _canonical._bundle_linux
_bundle_macos = _canonical._bundle_macos
_bundle_windows = _canonical._bundle_windows
_pe_extract_dll_imports = _canonical._pe_extract_dll_imports
verify_self_contained = _canonical.verify_self_contained


def collect_search_dirs(
    extra_search_dirs: list[Path] | None = None,
    project: str | None = _DEFAULT_PROJECT,
    lib_names: list[str] | None = None,
    extra_env_vars: list[str] | None = None,
) -> list[Path]:
    """Collect runtime library search directories defaulting to the ezsnmp_data_logger preset."""
    return list(
        _canonical.collect_search_dirs(
            extra_search_dirs=extra_search_dirs,
            project=project,
            lib_names=lib_names,
            extra_env_vars=extra_env_vars,
        )
    )


def bundle_artifact(
    artifact: Path,
    libs_dir: Path | None = None,
    extra_search_dirs: list[Path] | None = None,
    project: str | None = _DEFAULT_PROJECT,
    lib_names: list[str] | None = None,
    extra_env_vars: list[str] | None = None,
) -> dict[str, object]:
    """Bundle non-OS native libraries for artifact using ezsnmp_data_logger defaults."""
    return dict(
        _canonical.bundle_artifact(
            artifact,
            libs_dir=libs_dir,
            extra_search_dirs=extra_search_dirs,
            project=project,
            lib_names=lib_names,
            extra_env_vars=extra_env_vars,
        )
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint delegating to shared-workflows/scripts/bundle_native_package.py."""
    return int(_canonical.main(argv, default_project=_DEFAULT_PROJECT))


def __getattr__(name: str) -> Any:
    return getattr(_canonical, name)


if __name__ == "__main__":
    raise SystemExit(main())
