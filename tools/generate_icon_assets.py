#!/usr/bin/env python3
"""Thin shim delegating icon asset generation to carlkidcrypto/shared-workflows."""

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
_SCRIPT_NAME = "generate_icon_assets.py"
_RAW_URL = (
    f"https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/"
    f"{_SHARED_WORKFLOWS_SHA}/scripts/{_SCRIPT_NAME}"
)

ROOT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT_DIR / "ezsnmp_data_logger" / "gui" / "static"
SRC_LOGO_CANDIDATES = [
    ROOT_DIR.parent / "ezsnmp" / "images" / "ezsnmp_logo.jpeg",
    ROOT_DIR.parent / "ezsnmp" / "docs" / "_static" / "ezsnmp_logo.jpeg",
    STATIC_DIR / "ezsnmp_logo.jpeg",
]


def _resolve_canonical_script() -> Path:
    local = ROOT_DIR.parent / "shared-workflows" / "scripts" / _SCRIPT_NAME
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
    mod_name = "_shared_workflows_generate_icon_assets"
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
write_ico = _canonical.write_ico


def build_icons() -> list[Path]:
    """Generate browser favicons and desktop launcher icons for ezsnmp_data_logger."""
    return list(
        _canonical.build_icons(
            STATIC_DIR,
            logo_candidates=SRC_LOGO_CANDIDATES,
            logo_output_name="ezsnmp_logo.png",
            logo_output_size=1024,
            logo_crop_size=1180,
        )
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint delegating to shared-workflows/scripts/generate_icon_assets.py."""
    raw_args = list(sys.argv[1:] if argv is None else argv)
    forwarded: list[str] = []
    if not any(a == "--static-dir" or a.startswith("--static-dir=") for a in raw_args):
        forwarded.extend(["--static-dir", str(STATIC_DIR)])
    if not any(a == "--logo-source" or a.startswith("--logo-source=") for a in raw_args):
        for cand in SRC_LOGO_CANDIDATES:
            forwarded.extend(["--logo-source", str(cand)])
    if not any(a == "--logo-output-name" or a.startswith("--logo-output-name=") for a in raw_args):
        forwarded.extend(["--logo-output-name", "ezsnmp_logo.png"])
    if not any(a == "--logo-output-size" or a.startswith("--logo-output-size=") for a in raw_args):
        forwarded.extend(["--logo-output-size", "1024"])
    if not any(a == "--logo-crop-size" or a.startswith("--logo-crop-size=") for a in raw_args):
        forwarded.extend(["--logo-crop-size", "1180"])
    forwarded.extend(raw_args)
    return int(_canonical.main(forwarded))


def __getattr__(name: str) -> Any:
    return getattr(_canonical, name)


if __name__ == "__main__":
    raise SystemExit(main())
