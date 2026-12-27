#!/usr/bin/env python3
"""Thin shim delegating icon asset generation to carlkidcrypto/shared-workflows."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

_TOOLS_DIR = Path(__file__).resolve().parent
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from _shared_workflows_loader import load_shared_script  # noqa: E402

ROOT_DIR = _TOOLS_DIR.parent
STATIC_DIR = ROOT_DIR / "ezsnmp_data_logger" / "gui" / "static"
SRC_LOGO_CANDIDATES = [
    ROOT_DIR.parent / "ezsnmp" / "images" / "ezsnmp_logo.jpeg",
    ROOT_DIR.parent / "ezsnmp" / "docs" / "_static" / "ezsnmp_logo.jpeg",
    STATIC_DIR / "ezsnmp_logo.jpeg",
]

_canonical = load_shared_script("generate_icon_assets.py", repo_root=ROOT_DIR)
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
