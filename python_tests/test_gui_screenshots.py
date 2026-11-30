"""Automated Web Studio GUI screenshot capture tests.

Starts a live ``StudioHttpServer`` backed by ``CliSubprocessBridge`` in stub
SNMP mode, drives key UI workflows in headless Chromium via Playwright, asserts
zero uncaught JavaScript errors, and saves PNG screenshots to
``$EZSNMP_DL_SCREENSHOT_DIR`` (or ``tmp_path / "gui_screenshots"``).
"""

from __future__ import annotations

import json
import os
import threading
from pathlib import Path

import pytest

from ezsnmp_data_logger.gui.cli_bridge import CliSubprocessBridge
from ezsnmp_data_logger.gui.locale_manager import LocaleManager
from ezsnmp_data_logger.gui.server import StudioHttpServer

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _write_stub_config(tmp_path: Path, locale: str = "en") -> Path:
    cfg_path = tmp_path / "screenshot_config.json"
    db_path = tmp_path / "telemetry.sqlite"
    cfg = {
        "logger": {
            "poll_interval_ms": 500,
            "queue_depth": 1000,
            "worker_threads": 2,
            "max_cycles": 1,
        },
        "duts": [
            {
                "name": "lab-switch-01",
                "dut_ip": "127.0.0.1",
                "enabled": True,
                "snmp": {
                    "mode": "stub",
                    "version": "2c",
                    "community": "public",
                    "port_number": 161,
                },
                "metrics": [
                    {
                        "name": "sysUpTime",
                        "oid": "1.3.6.1.2.1.1.3.0",
                        "operation": "get",
                    },
                    {
                        "name": "sysName",
                        "oid": "1.3.6.1.2.1.1.5.0",
                        "operation": "get",
                    },
                    {
                        "name": "cpuLoad",
                        "oid": "1.3.6.1.4.1.9999.1.0",
                        "operation": "get",
                    },
                ],
            }
        ],
        "sinks": [
            {
                "type": "sqlite3",
                "enabled": True,
                "path": str(db_path),
            }
        ],
        "gui": {
            "frontend": "web",
            "theme": "dark",
            "locale": locale,
        },
    }
    cfg_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    return cfg_path


def _assert_valid_png(path: Path) -> None:
    assert path.is_file(), f"Expected screenshot file at {path}"
    data = path.read_bytes()
    assert data.startswith(PNG_SIGNATURE), f"{path.name} is not a valid PNG"
    assert len(data) > 5_000, f"{path.name} unexpectedly small ({len(data)} bytes)"


def test_web_studio_gui_screenshots(tmp_path: Path) -> None:
    """Capture screenshots of all key Web Studio GUI views during live testing."""
    playwright_sync = pytest.importorskip(
        "playwright.sync_api",
        reason="playwright is not installed in this environment",
    )

    locale = os.environ.get("EZSNMP_DL_SCREENSHOT_LOCALE", "en").strip().lower() or "en"
    out_dir_env = os.environ.get("EZSNMP_DL_SCREENSHOT_DIR", "").strip()
    out_dir = Path(out_dir_env).resolve() if out_dir_env else (tmp_path / "gui_screenshots")
    out_dir.mkdir(parents=True, exist_ok=True)

    cfg_path = _write_stub_config(tmp_path, locale=locale)
    bridge = CliSubprocessBridge(cfg_path)
    locale_mgr = LocaleManager(locale=locale)
    server = StudioHttpServer(("127.0.0.1", 0), bridge, locale_mgr=locale_mgr)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    page_errors: list[str] = []
    captured: list[Path] = []
    try:
        with playwright_sync.sync_playwright() as p:
            try:
                browser = p.chromium.launch(headless=True)
            except Exception as exc:  # pragma: no cover
                pytest.skip(f"Chromium browser unavailable for Playwright: {exc}")

            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.on("pageerror", lambda err: page_errors.append(str(err)))

            base_url = f"http://127.0.0.1:{port}/"
            page.goto(base_url, wait_until="networkidle")
            page.wait_for_selector("#tab-dashboard.active")

            # 1. Initial Live Dashboard (dark theme)
            shot = out_dir / "01_dashboard_initial_dark.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 2. Run 1 Cycle (--once) and capture updated dashboard
            page.click("#btn-once")
            page.wait_for_timeout(1500)
            shot = out_dir / "02_dashboard_after_cycle_dark.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 3. EzSnmp GET / WALK / SET tab
            page.click('button.tab[data-tab="studio"]')
            page.wait_for_selector("#tab-studio.active")
            page.wait_for_timeout(300)
            shot = out_dir / "03_ezsnmp_studio_tab.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 4. Data Explorer tab (populated from stub --once cycle)
            page.click('button.tab[data-tab="explorer"]')
            page.wait_for_selector("#tab-explorer.active")
            page.wait_for_timeout(500)
            shot = out_dir / "04_data_explorer_tab.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 5. JSON Settings & Schema tab
            page.click('button.tab[data-tab="json"]')
            page.wait_for_selector("#tab-json.active")
            page.wait_for_timeout(300)
            shot = out_dir / "05_json_settings_tab.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 6. CLI Command Audit tab
            page.click('button.tab[data-tab="audit"]')
            page.wait_for_selector("#tab-audit.active")
            page.wait_for_timeout(300)
            shot = out_dir / "06_cli_command_audit_tab.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            # 7. Light theme on Live Dashboard
            page.click('button.tab[data-tab="dashboard"]')
            page.wait_for_selector("#tab-dashboard.active")
            page.click("#btn-theme")
            page.wait_for_timeout(300)
            shot = out_dir / "07_dashboard_light_theme.png"
            page.screenshot(path=str(shot), full_page=True)
            captured.append(shot)

            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2.0)

    assert not page_errors, f"Uncaught JS page errors during GUI walkthrough: {page_errors}"
    assert len(captured) == 7
    for shot_path in captured:
        _assert_valid_png(shot_path)
