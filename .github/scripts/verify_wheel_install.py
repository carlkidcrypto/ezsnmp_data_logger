#!/usr/bin/env python3
"""Verify that a pip-installed ezsnmp-data-logger binary wheel is fully self-contained.

Run this script from a temporary directory outside the ezsnmp_data_logger source
tree (e.g. ``$RUNNER_TEMP``) so Python is guaranteed to import the wheel installed
into ``site-packages`` rather than local repository sources.
"""

from __future__ import annotations

import argparse
import gc
import importlib
import importlib.metadata
import json
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def assert_installed_from_site_packages(
    module_file: str,
    package_label: str = "ezsnmp_data_logger",
    repo_root: Path | None = None,
) -> Path:
    """Ensure *module_file* resides in site-packages and not inside *repo_root*."""
    resolved = Path(module_file).resolve()
    if repo_root is not None:
        resolved_repo = repo_root.resolve()
        if resolved.is_relative_to(resolved_repo):
            raise AssertionError(
                f"{package_label} was imported from the repository checkout ({resolved}) "
                f"instead of an installed wheel in site-packages."
            )
    parts_lower = {p.lower() for p in resolved.parts}
    if "site-packages" not in parts_lower and "dist-packages" not in parts_lower:
        raise AssertionError(
            f"Expected {package_label} to be imported from site-packages/dist-packages, "
            f"got: {resolved}"
        )
    return resolved


def verify_wheel_install(
    expected_version: str = "",
    repo_root: Path | None = None,
) -> None:
    """Run self-contained wheel import, SWIG native, SQLite3, Net-SNMP, CLI, and asset checks."""
    print(f"Platform: {platform.platform()}")
    print(f"Python:   {sys.version}")
    print(f"CWD:      {Path.cwd()}")
    print(f"System snmpget on PATH: {shutil.which('snmpget') or 'none (vanilla runner)'}")

    edl = importlib.import_module("ezsnmp_data_logger")
    module_file = getattr(edl, "__file__", None)
    if not module_file:
        raise AssertionError("ezsnmp_data_logger.__file__ is empty")
    resolved_pkg = assert_installed_from_site_packages(
        module_file,
        package_label="ezsnmp_data_logger",
        repo_root=repo_root,
    )
    print(f"Imported ezsnmp_data_logger from: {resolved_pkg}")

    installed_version = importlib.metadata.version("ezsnmp-data-logger")
    print(f"Installed ezsnmp-data-logger version: {installed_version}")
    if expected_version and installed_version != expected_version:
        raise AssertionError(
            f"Version mismatch: expected {expected_version!r}, got {installed_version!r}"
        )

    native_version = edl.version()
    if native_version != installed_version:
        raise AssertionError(
            f"Native version() mismatch: expected {installed_version!r}, got {native_version!r}"
        )

    # 1. Verify native SWIG C++ extension module loads cleanly
    ext_mod = importlib.import_module("ezsnmp_data_logger._ezsnmp_data_logger")
    print(
        f"Loaded native extension ezsnmp_data_logger._ezsnmp_data_logger: "
        f"{getattr(ext_mod, '__file__', 'builtin')}"
    )

    # 2. Verify self-contained native capabilities (embedded SQLite3 + bundled ezsnmp/Net-SNMP)
    assert edl.has_sqlite3_support() is True, "Expected SQLite3 support in wheel"
    assert edl.has_embedded_sqlite3() is True, "Expected embedded SQLite3 amalgamation in wheel"
    assert edl.has_ezsnmp_support() is True, "Expected bundled ezsnmp/Net-SNMP support in wheel"

    build_info = json.loads(edl.build_info_json(2))
    assert build_info["self_contained"] is True
    assert build_info["capabilities"]["sqlite3_sink"] is True
    assert build_info["capabilities"]["embedded_sqlite3"] is True
    print(f"Verified build_info: version={build_info['version']}, self_contained=True")

    # 3. Verify transitive ezsnmp wheel dependency is installed and loads cleanly
    ezsnmp = importlib.import_module("ezsnmp")
    ezsnmp_file = getattr(ezsnmp, "__file__", None)
    if not ezsnmp_file:
        raise AssertionError("ezsnmp.__file__ is empty")
    resolved_ezsnmp = assert_installed_from_site_packages(
        ezsnmp_file,
        package_label="ezsnmp",
        repo_root=repo_root,
    )
    print(f"Imported transitive ezsnmp from: {resolved_ezsnmp}")
    for ez_ext in (
        "ezsnmp._datatypes",
        "ezsnmp._exceptionsbase",
        "ezsnmp._netsnmpbase",
        "ezsnmp._sessionbase",
    ):
        mod = importlib.import_module(ez_ext)
        print(f"Loaded transitive extension {ez_ext}: {getattr(mod, '__file__', 'builtin')}")

    # 4. Verify template generation, config validation, and SWIG exception translation
    minimal_cfg = edl.generate_template_config_json("minimal")
    minimal_report = edl.validate_config(minimal_cfg)
    assert minimal_report.valid is True, f"Minimal template config invalid: {minimal_report.errors}"

    try:
        edl.parse_config("{invalid json")
    except ValueError as exc:
        print(f"Verified SWIG ConfigError -> ValueError path: {exc}")
    else:
        raise AssertionError("Expected ValueError for malformed JSON config")

    # 5. Exercise embedded SQLite3, CSV, and JSONL sinks end-to-end in a temp directory
    with tempfile.TemporaryDirectory(prefix="edl_wheel_verify_") as tmp_dir:
        tmp_path = Path(tmp_dir)
        sqlite_path = tmp_path / "telemetry.sqlite"
        csv_dir = tmp_path / "csv"
        jsonl_dir = tmp_path / "jsonl"

        stub_cfg_dict = {
            "logger": {
                "poll_interval_ms": 25,
                "queue_depth": 100,
                "worker_threads": 1,
                "max_cycles": 1,
            },
            "duts": [
                {
                    "name": "wheel-verify-dut",
                    "dut_ip": "127.0.0.1",
                    "enabled": True,
                    "snmp": {"mode": "stub", "version": "2c", "community": "public"},
                    "metrics": [
                        {
                            "name": "sysUpTime",
                            "oid": "1.3.6.1.2.1.1.3.0",
                            "operation": "get",
                        },
                        {
                            "name": "cpuTemp",
                            "oid": "1.3.6.1.4.1.99.1.0",
                            "operation": "get",
                        },
                    ],
                }
            ],
            "sinks": [
                {
                    "type": "sqlite3",
                    "enabled": True,
                    "path": str(sqlite_path),
                    "commit_every_n": 1,
                    "commit_every_ms": 50,
                },
                {
                    "type": "csv",
                    "enabled": True,
                    "dir": str(csv_dir),
                    "flush_every_n": 1,
                },
                {
                    "type": "jsonl",
                    "enabled": True,
                    "dir": str(jsonl_dir),
                    "flush_every_n": 1,
                },
            ],
            "gui": {"frontend": "auto", "theme": "dark"},
        }
        stub_cfg_json = json.dumps(stub_cfg_dict, indent=2)

        logger = edl.DataLogger(stub_cfg_json)
        batches = logger.run_once()
        logger.stop()
        del logger
        gc.collect()
        assert len(batches) == 1, f"Expected 1 batch from run_once(), got {len(batches)}"
        assert len(batches[0].samples) == 2

        inspected = json.loads(
            edl.DataLogger.inspect_json(stub_cfg_json, 10, "wheel-verify-dut", "", 2)
        )
        assert inspected["ok"] is True
        assert inspected["count"] == 2
        assert sqlite_path.is_file() and sqlite_path.stat().st_size > 0
        csv_files = [p for p in csv_dir.glob("*.csv") if p.stat().st_size > 0]
        jsonl_files = [p for p in jsonl_dir.glob("*.jsonl") if p.stat().st_size > 0]
        assert csv_files, f"Expected non-empty CSV sink output in {csv_dir}"
        assert jsonl_files, f"Expected non-empty JSONL sink output in {jsonl_dir}"
        print("Verified embedded SQLite3, CSV, and JSONL sink persistence.")

        # 6. Exercise bundled Net-SNMP UDP transport path against an unreachable local port
        live_cfg_dict = {
            "logger": {"poll_interval_ms": 100, "queue_depth": 16, "worker_threads": 1},
            "duts": [
                {
                    "name": "unreachable-dut",
                    "dut_ip": "127.0.0.1",
                    "enabled": True,
                    "snmp": {
                        "mode": "ezsnmp",
                        "version": "2c",
                        "community": "public",
                        "port_number": 19999,
                        "retries": 0,
                        "timeout": 1,
                    },
                    "metrics": [
                        {
                            "name": "sysDescr",
                            "oid": "1.3.6.1.2.1.1.1.0",
                            "operation": "get",
                        }
                    ],
                }
            ],
            "sinks": [],
        }
        probe_report = json.loads(
            edl.DataLogger.probe_json(json.dumps(live_cfg_dict), "unreachable-dut", 2)
        )
        probes = probe_report.get("results") or probe_report.get("duts") or []
        assert len(probes) == 1, f"Unexpected probe_json payload: {probe_report}"
        assert probes[0].get("reachable") is False or probes[0].get("ok") is False
        print(f"Verified bundled Net-SNMP probe path: {probes[0]}")

    # 7. Verify packaged CLI entry points (programmatic CliRunner + python -m + console script)
    cli_res = edl.CliRunner.execute(edl.StringVector(["version", "--json"]))
    assert cli_res.exit_code == 0, f"CliRunner failed: {cli_res.stderr_text}"
    cli_payload = json.loads(cli_res.stdout_text)
    assert cli_payload["version"] == installed_version

    mod_proc = subprocess.run(
        [sys.executable, "-m", "ezsnmp_data_logger", "version", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert json.loads(mod_proc.stdout)["version"] == installed_version

    console_bin = shutil.which("ezsnmp-data-logger")
    assert console_bin is not None, "Expected ezsnmp-data-logger console script on PATH"
    bin_proc = subprocess.run(
        [console_bin, "version", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert json.loads(bin_proc.stdout)["version"] == installed_version
    print(f"Verified CLI entry points ({console_bin}).")

    # 8. Verify packaged GUI static assets and locale bundle were included in the wheel
    pkg_dir = resolved_pkg.parent
    required_assets = [
        pkg_dir / "gui" / "locale.json",
        pkg_dir / "gui" / "static" / "index.html",
        pkg_dir / "gui" / "static" / "app.js",
        pkg_dir / "gui" / "static" / "styles.css",
    ]
    for asset in required_assets:
        assert asset.is_file(), f"Missing packaged GUI asset in wheel: {asset}"
    print(f"Verified {len(required_assets)} packaged GUI assets.")

    print("Self-contained ezsnmp-data-logger wheel verification PASSED!")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Verify pip-installed ezsnmp-data-logger wheel is self-contained on a vanilla runner."
        )
    )
    parser.add_argument(
        "--expected-version",
        default="",
        help="Optional exact ezsnmp-data-logger package version expected to be installed.",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="Optional repository checkout root that packages must NOT be imported from.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    # Remove CWD and repo_root from sys.path so Python only resolves installed packages
    blocked = {str(Path.cwd().resolve())}
    if args.repo_root is not None:
        blocked.add(str(args.repo_root.resolve()))
    sys.path = [p for p in sys.path if p and str(Path(p).resolve()) not in blocked]
    verify_wheel_install(
        expected_version=args.expected_version.strip(),
        repo_root=args.repo_root,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
