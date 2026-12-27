#!/usr/bin/env python3
"""Thin shim delegating SWIG 4.x binding generation to carlkidcrypto/shared-workflows."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from _shared_workflows_loader import load_shared_script  # noqa: E402

REPO_ROOT = _TOOLS_DIR.parent
INTERFACE_FILE = REPO_ROOT / "interface" / "ezsnmp_data_logger.i"
INCLUDE_DIR = REPO_ROOT / "include"

SWIG_LANGUAGE_TARGETS: dict[str, list[str]] = {
    "python": ["-python"],
    "javascript": ["-javascript", "-napi"],
    "csharp": ["-csharp", "-namespace", "EzSnmpDataLogger"],
    "go": ["-go", "-cgo", "-intgosize", "64"],
}

_canonical = load_shared_script("generate_swig_bindings.py", repo_root=REPO_ROOT)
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
