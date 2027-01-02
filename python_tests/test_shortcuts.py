"""Unit tests for Desktop and Start Menu shortcut creation (`install-shortcuts`)."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
from unittest.mock import MagicMock, patch

_SHORTCUTS_PATH = Path(__file__).resolve().parents[1] / "ezsnmp_data_logger" / "shortcuts.py"
_SPEC = importlib.util.spec_from_file_location("ezsnmp_data_logger_shortcuts", _SHORTCUTS_PATH)
assert _SPEC and _SPEC.loader
shortcuts = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(shortcuts)


def test_resolve_gui_python_prefers_pythonw_on_windows(tmp_path: Path) -> None:
    py = tmp_path / "python.exe"
    pyw = tmp_path / "pythonw.exe"
    py.write_bytes(b"")
    pyw.write_bytes(b"")

    assert shortcuts.resolve_gui_python(executable=py, platform="win32") == pyw
    assert shortcuts.resolve_gui_python(executable=py, platform="linux") == py


def test_build_windows_shortcut_script_uses_pythonw_and_icon(tmp_path: Path) -> None:
    script = shortcuts.build_windows_shortcut_script(
        target_exe=tmp_path / "pythonw.exe",
        arguments="-m ezsnmp_data_logger.cli gui --frontend tk",
        working_dir=tmp_path / "EzSnmpDataLogger",
        icon_path=tmp_path / "app_icon.ico",
        desktop=True,
        start_menu=True,
    )
    assert "WScript.Shell" in script
    assert "EzSnmp Data Logger.lnk" in script
    assert "-m ezsnmp_data_logger.cli gui --frontend tk" in script
    assert "app_icon.ico,0" in script
    assert "GetFolderPath('Desktop')" in script
    assert "Start Menu\\Programs" in script


def test_install_shortcuts_windows_invokes_powershell(tmp_path: Path) -> None:
    fake_proc = MagicMock(stdout="C:\\Users\\test\\Desktop\\EzSnmp Data Logger.lnk\n")
    with patch.object(shortcuts.subprocess, "run", return_value=fake_proc) as mock_run:
        created = shortcuts.install_shortcuts(
            frontend="tk",
            desktop=True,
            start_menu=True,
            platform="win32",
            executable=tmp_path / "python.exe",
            home_dir=tmp_path,
        )
    assert created == ["C:\\Users\\test\\Desktop\\EzSnmp Data Logger.lnk"]
    assert mock_run.called
    cmd = mock_run.call_args.args[0]
    assert cmd[0] == "powershell.exe"


def test_install_shortcuts_linux_creates_desktop_entries(tmp_path: Path) -> None:
    created = shortcuts.install_shortcuts(
        frontend="web",
        desktop=True,
        start_menu=True,
        platform="linux",
        executable=Path("/usr/bin/python3"),
        home_dir=tmp_path,
    )
    assert len(created) == 2
    for path_str in created:
        p = Path(path_str)
        assert p.is_file()
        text = p.read_text(encoding="utf-8")
        assert "Name=EzSnmp Data Logger" in text
        assert "-m ezsnmp_data_logger.cli gui --frontend web" in text


def test_install_shortcuts_macos_writes_executable_launcher(tmp_path: Path) -> None:
    exec_path = Path("/usr/bin/python3")
    created = shortcuts.install_shortcuts(
        platform="darwin",
        executable=exec_path,
        home_dir=tmp_path,
    )
    launcher = tmp_path / "Desktop" / "EzSnmp Data Logger.command"
    assert created == [str(launcher)]
    assert launcher.is_file()
    assert launcher.read_text(encoding="utf-8") == (
        f'#!/bin/bash\nexec "{exec_path}" -m ezsnmp_data_logger.cli gui --frontend tk\n'
    )
    if os.name != "nt":
        assert launcher.stat().st_mode & 0o111


def test_install_shortcuts_with_no_locations_writes_nothing(tmp_path: Path) -> None:
    created = shortcuts.install_shortcuts(
        desktop=False, start_menu=False, platform="linux", home_dir=tmp_path
    )
    assert created == []
    assert not list(tmp_path.iterdir())


def test_linux_entry_falls_back_to_theme_icon_when_bundle_missing(tmp_path: Path) -> None:
    with patch.object(shortcuts.Path, "is_file", return_value=False):
        created = shortcuts.install_shortcuts(
            desktop=False,
            platform="linux",
            executable=Path("/usr/bin/python3"),
            home_dir=tmp_path,
        )
    assert "Icon=ezsnmp-data-logger\n" in Path(created[0]).read_text(encoding="utf-8")


def test_install_shortcuts_cli_dry_run(capsys) -> None:
    rc = shortcuts.main(["--dry-run", "--frontend", "tk"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "[dry-run]" in out
