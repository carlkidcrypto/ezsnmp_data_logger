#!/usr/bin/env python3
"""Thin shim delegating desktop application packaging to carlkidcrypto/shared-workflows."""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from dataclasses import replace
from pathlib import Path
from types import ModuleType
from typing import Any

_SHARED_WORKFLOWS_SHA = "e81b0e5715f292f1345242a415aa4da1e4a95899"
_SCRIPT_NAME = "package_desktop_app.py"
_DEFAULT_PRESET = "ezsnmp_data_logger"
_RAW_URL = (
    f"https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/"
    f"{_SHARED_WORKFLOWS_SHA}/scripts/{_SCRIPT_NAME}"
)

_TOOLS_DIR = Path(__file__).resolve().parent
REPO_ROOT = _TOOLS_DIR.parent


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
    mod_name = "_shared_workflows_package_desktop_app"
    if mod_name in sys.modules:
        return sys.modules[mod_name]
    if str(_TOOLS_DIR) not in sys.path:
        sys.path.insert(0, str(_TOOLS_DIR))
    script_path = _resolve_canonical_script()
    spec = importlib.util.spec_from_file_location(mod_name, script_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load canonical script: {script_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


_canonical = _load_canonical()

find_iscc_compiler = _canonical.find_iscc_compiler
find_makeappx = _canonical.find_makeappx
format_msix_version = _canonical.format_msix_version
resolve_platform = _canonical.resolve_platform


def _current_config() -> Any:
    return replace(_canonical.APP_PRESETS[_DEFAULT_PRESET], repo_root=REPO_ROOT)


def read_version() -> str:
    """Read the current ezsnmp_data_logger CalSemVer string."""
    return str(_canonical.read_version(_current_config()))


def build_pyinstaller_cmd(
    target_os: str,
    version: str,
    dist_dir: Path,
    build_dir: Path,
) -> list[str]:
    """Assemble the PyInstaller command for ezsnmp_data_logger."""
    del version
    return list(_canonical.build_pyinstaller_cmd(_current_config(), target_os, dist_dir, build_dir))


def build_msix_package(
    dist_dir: Path,
    exe_src: Path,
    version: str,
    arch: str,
) -> Path | None:
    """Build a Windows Store MSIX package for ezsnmp_data_logger."""
    orig_makeappx = _canonical.find_makeappx
    _canonical.find_makeappx = find_makeappx
    try:
        return _canonical.build_msix_package(_current_config(), dist_dir, exe_src, version, arch)
    finally:
        _canonical.find_makeappx = orig_makeappx


def package_windows_artifacts(
    dist_dir: Path,
    version: str,
    arch: str,
    skip_installer: bool = False,
) -> list[Path]:
    """Generate Windows standalone EXE, ZIP archives, Inno Setup installer, and MSIX."""
    orig_iscc = _canonical.find_iscc_compiler
    orig_makeappx = _canonical.find_makeappx
    _canonical.find_iscc_compiler = find_iscc_compiler
    _canonical.find_makeappx = find_makeappx
    try:
        return list(
            _canonical.package_windows_artifacts(
                _current_config(),
                dist_dir,
                version,
                arch,
                skip_installer=skip_installer,
            )
        )
    finally:
        _canonical.find_iscc_compiler = orig_iscc
        _canonical.find_makeappx = orig_makeappx


def package_macos_dmg(dist_dir: Path, version: str, arch: str) -> Path:
    """Wrap EzSnmpDataLogger.app into a compressed DMG and ZIP archive."""
    return Path(_canonical.package_macos_dmg(_current_config(), dist_dir, version, arch))


def package_linux_artifacts(
    dist_dir: Path,
    version: str,
    arch: str,
    skip_deb: bool = False,
    skip_rpm: bool = False,
) -> list[Path]:
    """Generate Linux standalone binary, tarball, Debian .deb, and RPM .rpm packages."""
    return list(
        _canonical.package_linux_artifacts(
            _current_config(),
            dist_dir,
            version,
            arch,
            skip_deb=skip_deb,
            skip_rpm=skip_rpm,
        )
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint delegating to shared-workflows/scripts/package_desktop_app.py."""
    raw_args = list(sys.argv[1:] if argv is None else argv)
    forwarded: list[str] = []
    if not any(a == "--repo-root" or a.startswith("--repo-root=") for a in raw_args):
        forwarded.extend(["--repo-root", str(REPO_ROOT)])
    forwarded.extend(raw_args)
    return int(_canonical.main(forwarded, default_preset=_DEFAULT_PRESET))


def __getattr__(name: str) -> Any:
    return getattr(_canonical, name)


if __name__ == "__main__":
    raise SystemExit(main())
