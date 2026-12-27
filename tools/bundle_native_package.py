#!/usr/bin/env python3
"""Thin shim delegating native library bundling to carlkidcrypto/shared-workflows."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from _shared_workflows_loader import load_shared_script  # noqa: E402

_DEFAULT_PROJECT = "ezsnmp_data_logger"
REPO_ROOT = _TOOLS_DIR.parent

_canonical = load_shared_script("bundle_native_package.py", repo_root=REPO_ROOT)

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
