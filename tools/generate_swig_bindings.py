#!/usr/bin/env python3
"""Thin shim delegating SWIG 4.x binding generation to carlkidcrypto/shared-workflows."""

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
_SCRIPT_NAME = "generate_swig_bindings.py"
_RAW_URL = (
    f"https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/"
    f"{_SHARED_WORKFLOWS_SHA}/scripts/{_SCRIPT_NAME}"
)

REPO_ROOT = Path(__file__).resolve().parent.parent
INTERFACE_FILE = REPO_ROOT / "interface" / "ezsnmp_data_logger.i"
INCLUDE_DIR = REPO_ROOT / "include"

SWIG_LANGUAGE_TARGETS: dict[str, list[str]] = {
    "python": ["-python"],
    "javascript": ["-javascript", "-napi"],
    "csharp": ["-csharp", "-namespace", "EzSnmpDataLogger"],
    "go": ["-go", "-cgo", "-intgosize", "64"],
}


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
    mod_name = "_shared_workflows_generate_swig_bindings"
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
DEFAULT_CONFIG = _canonical.SwigGenerationConfig(
    interface_file=INTERFACE_FILE,
    include_dirs=(INCLUDE_DIR,),
    cpp_std="c++17",
    csharp_namespace="EzSnmpDataLogger",
)


def generate_for_language(
    swig_bin: str,
    lang: str,
    out_root: Path,
) -> dict[str, object]:
    """Invoke SWIG for a single target language using ezsnmp_data_logger defaults."""
    return dict(_canonical.generate_for_language(swig_bin, lang, out_root, DEFAULT_CONFIG))


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint delegating to shared-workflows/scripts/generate_swig_bindings.py."""
    raw_args = list(sys.argv[1:] if argv is None else argv)
    forwarded: list[str] = []
    if not any(a == "--interface" or a.startswith("--interface=") for a in raw_args):
        forwarded.extend(["--interface", str(INTERFACE_FILE)])
    if not any(a == "--include-dir" or a.startswith("--include-dir=") for a in raw_args):
        forwarded.extend(["--include-dir", str(INCLUDE_DIR)])
    if not any(a == "--cpp-std" or a.startswith("--cpp-std=") for a in raw_args):
        forwarded.extend(["--cpp-std", "c++17"])
    if not any(a == "--csharp-namespace" or a.startswith("--csharp-namespace=") for a in raw_args):
        forwarded.extend(["--csharp-namespace", "EzSnmpDataLogger"])
    if not any(
        a in ("--output-dir", "--out-dir")
        or a.startswith("--output-dir=")
        or a.startswith("--out-dir=")
        for a in raw_args
    ):
        forwarded.extend(["--output-dir", str(REPO_ROOT / "build" / "swig_generated")])
    forwarded.extend(raw_args)
    return int(_canonical.main(forwarded))


def __getattr__(name: str) -> Any:
    return getattr(_canonical, name)


if __name__ == "__main__":
    raise SystemExit(main())
