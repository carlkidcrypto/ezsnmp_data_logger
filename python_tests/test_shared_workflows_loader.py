"""Unit tests for tools._shared_workflows_loader download retry and caching behavior."""

from __future__ import annotations

import io
import sys
import urllib.error
from pathlib import Path
from unittest.mock import patch

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from tools import _shared_workflows_loader as loader


class _FakeResponse(io.BytesIO):
    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        self.close()


def _http_error(
    code: int, url: str = "https://example.invalid/script.py"
) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(url, code, f"HTTP {code}", hdrs=None, fp=None)


def test_download_script_retries_transient_503_and_succeeds() -> None:
    """Verify _download_script retries HTTP 503 with exponential backoff and returns bytes."""
    url = "https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/deadbeef/scripts/foo.py"
    calls = 0
    sleep_delays: list[float] = []

    def fake_urlopen(req: object, timeout: float = 0.0) -> _FakeResponse:
        nonlocal calls
        calls += 1
        if calls < 3:
            raise _http_error(503, url)
        return _FakeResponse(b"print('ok')\n")

    with (
        patch.object(loader.urllib.request, "urlopen", side_effect=fake_urlopen),
        patch.object(loader.time, "sleep", side_effect=sleep_delays.append),
    ):
        payload = loader._download_script(url, max_attempts=5, initial_delay=0.5)

    assert payload == b"print('ok')\n"
    assert calls == 3
    assert sleep_delays == [0.5, 1.0]


def test_download_script_retries_network_error_and_succeeds() -> None:
    """Verify _download_script retries URLError/TimeoutError and succeeds on recovery."""
    url = "https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/deadbeef/scripts/bar.py"
    attempts = 0
    sleep_delays: list[float] = []

    def fake_urlopen(req: object, timeout: float = 0.0) -> _FakeResponse:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise urllib.error.URLError("temporary dns failure")
        if attempts == 2:
            raise TimeoutError("timed out")
        return _FakeResponse(b"VALUE = 42\n")

    with (
        patch.object(loader.urllib.request, "urlopen", side_effect=fake_urlopen),
        patch.object(loader.time, "sleep", side_effect=sleep_delays.append),
    ):
        payload = loader._download_script(url, max_attempts=5, initial_delay=0.25)

    assert payload == b"VALUE = 42\n"
    assert attempts == 3
    assert sleep_delays == [0.25, 0.5]


def test_download_script_non_retryable_404_raises_immediately() -> None:
    """Verify non-retryable HTTP 404 is raised on the first attempt without sleeping."""
    url = "https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/deadbeef/scripts/404.py"
    calls = 0

    def fake_urlopen(req: object, timeout: float = 0.0) -> _FakeResponse:
        nonlocal calls
        calls += 1
        raise _http_error(404, url)

    with (
        patch.object(loader.urllib.request, "urlopen", side_effect=fake_urlopen),
        patch.object(loader.time, "sleep") as mock_sleep,
        pytest.raises(urllib.error.HTTPError) as exc_info,
    ):
        loader._download_script(url, max_attempts=5, initial_delay=1.0)

    assert exc_info.value.code == 404
    assert calls == 1
    mock_sleep.assert_not_called()


def test_download_script_exhausts_retries_on_persistent_503() -> None:
    """Verify persistent HTTP 503 stops after max_attempts and re-raises."""
    url = "https://raw.githubusercontent.com/carlkidcrypto/shared-workflows/deadbeef/scripts/503.py"
    calls = 0
    sleep_delays: list[float] = []

    def fake_urlopen(req: object, timeout: float = 0.0) -> _FakeResponse:
        nonlocal calls
        calls += 1
        raise _http_error(503, url)

    with (
        patch.object(loader.urllib.request, "urlopen", side_effect=fake_urlopen),
        patch.object(loader.time, "sleep", side_effect=sleep_delays.append),
        pytest.raises(urllib.error.HTTPError) as exc_info,
    ):
        loader._download_script(url, max_attempts=4, initial_delay=0.5)

    assert exc_info.value.code == 503
    assert calls == 4
    assert sleep_delays == [0.5, 1.0, 2.0]


def test_resolve_shared_script_downloads_and_caches(tmp_path: Path) -> None:
    """Verify resolve_shared_script caches downloaded scripts and avoids re-downloading."""
    fake_repo = tmp_path / "repo"
    fake_repo.mkdir()
    fake_tmp = tmp_path / "tmp"
    fake_tmp.mkdir()
    sha = "0123456789abcdef0123456789abcdef01234567"

    with (
        patch.object(loader.tempfile, "gettempdir", return_value=str(fake_tmp)),
        patch.object(loader, "_download_script", return_value=b"X = 1\n") as mock_dl,
    ):
        first = loader.resolve_shared_script("sample_script.py", sha=sha, repo_root=fake_repo)
        second = loader.resolve_shared_script("sample_script.py", sha=sha, repo_root=fake_repo)

    assert first == second
    assert first.is_file()
    assert first.read_bytes() == b"X = 1\n"
    mock_dl.assert_called_once()
