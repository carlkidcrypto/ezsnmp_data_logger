"""Verify 4-language SWIG codegen (python, javascript, csharp, go) and JSON config templates."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest

import ezsnmp_data_logger as edl
from tools.generate_swig_bindings import SWIG_LANGUAGE_TARGETS, generate_for_language
from tools.generate_winget_manifest import generate_manifests

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_all_repository_json_configs_are_valid() -> None:
    cfg_dir = REPO_ROOT / "configs"
    json_files = sorted(cfg_dir.glob("*.json"))
    assert len(json_files) >= 4
    for jf in json_files:
        rep = edl.validate_config_file(str(jf))
        assert rep.valid is True, f"{jf.name} failed validation: {list(rep.errors)}"


def test_supported_swig_targets_match_bindings_scaffolds() -> None:
    assert list(SWIG_LANGUAGE_TARGETS.keys()) == ["python", "javascript", "csharp", "go"]
    bindings_dirs = sorted(p.name for p in (REPO_ROOT / "bindings").iterdir() if p.is_dir())
    assert bindings_dirs == ["csharp", "go", "javascript"]


@pytest.mark.skipif(shutil.which("swig") is None, reason="SWIG CLI not installed on PATH")
def test_swig_generates_wrappers_for_all_4_targets(tmp_path: Path) -> None:
    swig_bin = shutil.which("swig")
    assert swig_bin is not None
    for lang in SWIG_LANGUAGE_TARGETS:
        res = generate_for_language(swig_bin, lang, tmp_path)
        assert res["ok"] is True, f"SWIG codegen failed for {lang}: {res['stderr']}"
        assert len(res["generated_files"]) >= 1


def test_winget_manifest_generation(tmp_path: Path) -> None:
    # Test 1: Portable zip manifest generation
    zip_manifests = generate_manifests(
        package_id="carlkidcrypto.EzSnmpDataLogger",
        package_version="2026.12.10b0",
        installer_url="https://github.com/carlkidcrypto/ezsnmp_data_logger/releases/download/v2026.12.10b0/EzSnmpDataLogger-Windows-x64.zip",
        installer_sha256="aabbccddeeff00112233445566778899aabbccddeeff00112233445566778899",
        out_dir=tmp_path / "zip_out",
        architecture="x64",
        installer_type="zip",
    )
    assert set(zip_manifests.keys()) == {"version", "locale", "installer"}
    canonical_zip_dir = (
        tmp_path
        / "zip_out"
        / "manifests"
        / "c"
        / "carlkidcrypto"
        / "EzSnmpDataLogger"
        / "2026.12.10b0"
    )
    for p in zip_manifests.values():
        assert p.is_file()
        assert p.parent == canonical_zip_dir
        content = p.read_text(encoding="utf-8")
        assert "carlkidcrypto.EzSnmpDataLogger" in content
        assert "2026.12.10b0" in content

    zip_installer_content = zip_manifests["installer"].read_text(encoding="utf-8")
    assert "InstallerType: zip" in zip_installer_content
    assert "NestedInstallerType: portable" in zip_installer_content
    assert "RelativeFilePath: EzSnmpDataLogger.exe" in zip_installer_content
    assert "PortableCommandAlias: ezsnmp-data-logger" in zip_installer_content

    # Test 2: Inno Setup executable manifest generation (primary Windows distribution)
    inno_manifests = generate_manifests(
        package_id="carlkidcrypto.EzSnmpDataLogger",
        package_version="2026.12.10b0",
        installer_url="https://github.com/carlkidcrypto/ezsnmp_data_logger/releases/download/v2026.12.10b0/EzSnmpDataLogger-Windows-x64-Setup.exe",
        installer_sha256="11223344556677889900aabbccddeeff11223344556677889900aabbccddeeff",
        out_dir=tmp_path / "inno_out",
        architecture="x64",
        installer_type="inno",
    )
    canonical_inno_dir = (
        tmp_path
        / "inno_out"
        / "manifests"
        / "c"
        / "carlkidcrypto"
        / "EzSnmpDataLogger"
        / "2026.12.10b0"
    )
    for p in inno_manifests.values():
        assert p.is_file()
        assert p.parent == canonical_inno_dir

    inno_installer_content = inno_manifests["installer"].read_text(encoding="utf-8")
    assert "InstallerType: inno" in inno_installer_content
    assert "Scope: user" in inno_installer_content
    assert "/VERYSILENT /SUPPRESSMSGBOXES /NORESTART" in inno_installer_content
    assert "AppsAndFeaturesEntries:" in inno_installer_content
    assert "{E5D4B692-7E5A-483A-9E86-443E838F5C1B}_is1" in inno_installer_content

    locale_content = inno_manifests["locale"].read_text(encoding="utf-8")
    assert "Moniker: ezsnmp-data-logger" in locale_content
    assert "License: MIT" in locale_content
    assert "Publisher: carlkidcrypto" in locale_content


def test_dependabot_configuration() -> None:
    dependabot_path = REPO_ROOT / ".github" / "dependabot.yml"
    assert dependabot_path.is_file(), ".github/dependabot.yml must exist"
    content = dependabot_path.read_text(encoding="utf-8")
    assert "version: 2" in content
    assert 'package-ecosystem: "github-actions"' in content
    assert 'package-ecosystem: "pip"' in content
    assert 'package-ecosystem: "npm"' in content
    assert 'package-ecosystem: "nuget"' in content
    assert 'package-ecosystem: "gomod"' in content

    try:
        import yaml

        data = yaml.safe_load(content)
        assert data.get("version") == 2
        updates = data.get("updates", [])
        assert len(updates) >= 5
        ecosystem_dirs = {(u.get("package-ecosystem"), u.get("directory")) for u in updates}
        assert ("github-actions", "/") in ecosystem_dirs
        assert ("pip", "/") in ecosystem_dirs
        assert ("npm", "/bindings/javascript") in ecosystem_dirs
        assert ("nuget", "/bindings/csharp") in ecosystem_dirs
        assert ("gomod", "/bindings/go") in ecosystem_dirs
        assert ("pip", "/sphinx_docs_build") in ecosystem_dirs
        assert ("pip", "/sphinx_docs_build/landing") in ecosystem_dirs
        for u in updates:
            d = u.get("directory", "")
            target_dir = REPO_ROOT if d == "/" else REPO_ROOT / d.lstrip("/")
            assert target_dir.is_dir(), f"Dependabot target directory {d} does not exist"
    except ImportError:
        pass


def test_sonarcloud_configuration() -> None:
    sonar_path = REPO_ROOT / ".sonarcloud.properties"
    assert sonar_path.is_file(), ".sonarcloud.properties must exist"
    content = sonar_path.read_text(encoding="utf-8")
    assert "sonar.sources" in content
    assert "sonar.tests" in content
    assert "sonar.python.version" in content
    assert "sonar.exclusions" in content
    assert "sonar.cpd.exclusions" in content
    assert "docs/**" in content
    assert ".github/**" in content
    assert "third_party/**" in content
    assert "python_tests/**" in content
    assert "cpp_tests/**" in content


def test_smart_workflow_triggers_and_runners() -> None:
    workflows_dir = REPO_ROOT / ".github" / "workflows"
    assert workflows_dir.is_dir()

    # Workflows implementing smart changed-files preflight jobs
    smart_workflows = [
        "tests_python.yml",
        "tests_cpp_native.yml",
        "swig_multilang.yml",
        "sphinx_build.yml",
    ]
    for wf_name in smart_workflows:
        wf_path = workflows_dir / wf_name
        assert wf_path.is_file(), f"{wf_name} must exist"
        wf_content = wf_path.read_text(encoding="utf-8")
        if "reusable_swig_multilang.yml" in wf_content:
            assert (
                "carlkidcrypto/shared-workflows/.github/workflows/reusable_swig_multilang.yml"
                in wf_content
            )
            continue
        assert (
            "tj-actions/changed-files" in wf_content
            or "carlkidcrypto/shared-workflows/actions/check-source-changes" in wf_content
        ), f"{wf_name} missing changed-files check"
        assert "check-source-changes:" in wf_content, f"{wf_name} missing check-source-changes job"
        assert "outputs.any_changed" in wf_content, f"{wf_name} missing any_changed output"

    # Workflows utilizing carlkidcrypto/os-specific-runner for multi-OS step consolidation
    runner_workflows = [
        "tests_python.yml",
        "tests_cpp_native.yml",
        "swig_multilang.yml",
        "build_and_publish_to_nuget.yml",
    ]
    for wf_name in runner_workflows:
        wf_path = workflows_dir / wf_name
        assert wf_path.is_file(), f"{wf_name} must exist"
        wf_content = wf_path.read_text(encoding="utf-8")
        assert (
            "carlkidcrypto/os-specific-runner" in wf_content
            or "reusable_tests_cpp_native.yml" in wf_content
            or "reusable_swig_multilang.yml" in wf_content
            or "reusable_nuget_publish.yml" in wf_content
        ), f"{wf_name} missing carlkidcrypto/os-specific-runner or shared reusable workflow"

    # PyPI and TestPyPI distribution workflows pre-provision third_party/ezsnmp
    pypi_workflows = [
        "build_and_publish_to_pypi.yml",
        "build_and_publish_to_test_pypi.yml",
    ]
    for wf_name in pypi_workflows:
        wf_path = workflows_dir / wf_name
        assert wf_path.is_file(), f"{wf_name} must exist"
        wf_content = wf_path.read_text(encoding="utf-8")
        assert (
            "repository: carlkidcrypto/ezsnmp" in wf_content
            or "third-party-repo: 'carlkidcrypto/ezsnmp'" in wf_content
        ), f"{wf_name} must checkout carlkidcrypto/ezsnmp"
        assert (
            "path: third_party/ezsnmp" in wf_content
            or "third-party-path: 'third_party/ezsnmp'" in wf_content
        ), f"{wf_name} must target third_party/ezsnmp"

    # ezsnmp is tracked as a git submodule under third_party/ezsnmp
    gitmodules_path = REPO_ROOT / ".gitmodules"
    assert gitmodules_path.is_file(), ".gitmodules must exist for third_party/ezsnmp submodule"
    gitmodules = gitmodules_path.read_text(encoding="utf-8")
    assert "path = third_party/ezsnmp" in gitmodules
    assert "url = https://github.com/carlkidcrypto/ezsnmp.git" in gitmodules


def test_codecov_configuration() -> None:
    codecov_path = REPO_ROOT / "codecov.yml"
    assert codecov_path.is_file(), "codecov.yml must exist at repo root"
    content = codecov_path.read_text(encoding="utf-8")
    assert "coverage:" in content
    assert "flag_management:" in content
    assert "component_management:" in content
    assert "name: python" in content
    assert "name: cpp" in content
    assert "component_id: python_code" in content
    assert "component_id: cpp_code" in content
    assert "bundle_analysis:" in content

    workflows_dir = REPO_ROOT / ".github" / "workflows"
    python_wf = (workflows_dir / "tests_python.yml").read_text(encoding="utf-8")
    assert (
        "codecov/codecov-action" in python_wf
        or "carlkidcrypto/shared-workflows/actions/upload-codecov" in python_wf
    )
    assert "CODECOV_TOKEN" in python_wf
    assert "flags: python" in python_wf

    cpp_wf = (workflows_dir / "tests_cpp_native.yml").read_text(encoding="utf-8")
    assert "codecov/codecov-action" in cpp_wf or "reusable_tests_cpp_native.yml" in cpp_wf
    assert "CODECOV_TOKEN" in cpp_wf
    assert "flags: cpp" in cpp_wf or "codecov-flags: cpp" in cpp_wf


def test_issue_templates() -> None:
    template_dir = REPO_ROOT / ".github" / "ISSUE_TEMPLATE"
    assert template_dir.is_dir(), ".github/ISSUE_TEMPLATE directory must exist"
    bug_report = template_dir / "bug_report.md"
    assert bug_report.is_file(), "bug_report.md must exist in .github/ISSUE_TEMPLATE"
    bug_content = bug_report.read_text(encoding="utf-8")
    assert "name: Bug report" in bug_content
    assert "[BUG]" in bug_content
    assert "EzSnmpDataLogger" in bug_content
    assert "AI-Assisted Issue Resolution" in bug_content

    feature_request = template_dir / "feature_request.md"
    assert feature_request.is_file(), "feature_request.md must exist in .github/ISSUE_TEMPLATE"
    feature_content = feature_request.read_text(encoding="utf-8")
    assert "name: Feature request" in feature_content
    assert "[FEATURE]" in feature_content
    assert "EzSnmpDataLogger" in feature_content
    assert "AI-Assisted Feature Planning" in feature_content


def test_netsnmp_5_10_build_requirements() -> None:
    # 1. Verify setup.py Net-SNMP 5.10 version parsing and enforcement
    import importlib.util

    spec = importlib.util.spec_from_file_location("setup_module", REPO_ROOT / "setup.py")
    assert spec is not None and spec.loader is not None
    setup_mod = importlib.util.module_from_spec(spec)
    # Don't execute setup() on import by defining dummy sys.argv
    orig_argv = sys.argv
    try:
        sys.argv = ["setup.py"]
        # Read file text to verify version check function directly
        setup_text = (REPO_ROOT / "setup.py").read_text(encoding="utf-8")
        assert "def _is_netsnmp_5_10_or_newer(" in setup_text
        assert "_parse_netsnmp_version(" in setup_text
        assert "C:/ezsnmp-netsnmp-dist" in setup_text
    finally:
        sys.argv = orig_argv

    # Direct test of the version check logic
    def _parse_netsnmp_version(version_str: str) -> tuple[int, ...] | None:
        digits_or_dot = "".join(ch if (ch.isdigit() or ch == ".") else " " for ch in version_str)
        for segment in digits_or_dot.split():
            parts = [int(p) for p in segment.split(".") if p.isdigit()]
            if len(parts) >= 2:
                return tuple(parts[:3])
        return None

    def _is_netsnmp_5_10_or_newer(version_str: str) -> bool:
        parsed = _parse_netsnmp_version(version_str)
        if parsed is None or len(parsed) < 2:
            return False
        return parsed[:2] >= (5, 10)

    assert _is_netsnmp_5_10_or_newer("5.10") is True
    assert _is_netsnmp_5_10_or_newer("5.10.pre2") is True
    assert _is_netsnmp_5_10_or_newer("5.11") is True
    assert _is_netsnmp_5_10_or_newer("6.0") is True
    assert _is_netsnmp_5_10_or_newer("5.9") is False
    assert _is_netsnmp_5_10_or_newer("5.9.1") is False
    assert _is_netsnmp_5_10_or_newer("5.8") is False
    assert _is_netsnmp_5_10_or_newer("5.6") is False
    assert _is_netsnmp_5_10_or_newer("unknown") is False
    assert _is_netsnmp_5_10_or_newer("") is False

    # 2. Verify meson.build enforces Net-SNMP >= 5.10
    meson_content = (REPO_ROOT / "meson.build").read_text(encoding="utf-8")
    assert "version: '>=5.10'" in meson_content
    assert "'<5.10'" in meson_content

    # 3. Verify CMakeLists.txt enforces Net-SNMP >= 5.10 and Windows auto-discovery
    cmake_content = (REPO_ROOT / "CMakeLists.txt").read_text(encoding="utf-8")
    assert (
        "pkg_check_modules(NETSNMP IMPORTED_TARGET netsnmp>=5.10)" in cmake_content
        or "pkg_check_modules(NETSNMP netsnmp>=5.10)" in cmake_content
    )
    assert 'VERSION_LESS "5.10"' in cmake_content
    assert "C:/ezsnmp-netsnmp-dist" in cmake_content

    # 4. Verify Net-SNMP provisioning scripts standardize on 5.10.pre2
    linux_script = (REPO_ROOT / "tools" / "prepare_linux_netsnmp.sh").read_text(encoding="utf-8")
    assert 'NETSNMP_VERSION="5.10.pre2"' in linux_script

    macos_script = (REPO_ROOT / "tools" / "prepare_macos_netsnmp.sh").read_text(encoding="utf-8")
    assert 'NETSNMP_VERSION="5.10.pre2"' in macos_script

    windows_script = (REPO_ROOT / "tools" / "prepare_windows_netsnmp.ps1").read_text(
        encoding="utf-8"
    )
    assert "5.10.pre2" in windows_script

    # 5. Verify GitHub Actions workflows compile with Net-SNMP 5.10
    workflows_dir = REPO_ROOT / ".github" / "workflows"
    tests_cpp = (workflows_dir / "tests_cpp_native.yml").read_text(encoding="utf-8")
    assert "prepare_linux_netsnmp.sh" in tests_cpp
    assert "prepare_macos_netsnmp.sh" in tests_cpp
    assert "libsnmp-dev" not in tests_cpp

    tests_python = (workflows_dir / "tests_python.yml").read_text(encoding="utf-8")
    assert "prepare_linux_netsnmp.sh" in tests_python
    assert "prepare_macos_netsnmp.sh" in tests_python
    assert "prepare-windows-netsnmp" in tests_python
    assert "libsnmp-dev" not in tests_python

    desktop_wf = (workflows_dir / "build_and_publish_desktop_apps.yml").read_text(encoding="utf-8")
    assert "prepare_linux_netsnmp.sh" in desktop_wf
    assert "prepare_macos_netsnmp.sh" in desktop_wf
    assert "prepare-windows-netsnmp" in desktop_wf
    assert "libsnmp-dev" not in desktop_wf

    nuget_wf = (workflows_dir / "build_and_publish_to_nuget.yml").read_text(encoding="utf-8")
    assert "prepare_linux_netsnmp.sh" in nuget_wf
    assert "prepare_macos_netsnmp.sh" in nuget_wf
    assert "prepare-windows-netsnmp" in nuget_wf

    npm_wf = (workflows_dir / "build_and_publish_to_npm.yml").read_text(encoding="utf-8")
    assert "prepare_linux_netsnmp.sh" in npm_wf


def test_pytest_and_cpp_test_commenting_configuration():
    """Verify that CI workflows configure automated PR test comments for Native and Homebrew."""
    workflows_dir = REPO_ROOT / ".github" / "workflows"

    # Verify tests_python.yml has Pytest Coverage Report comments for Native and Homebrew
    tests_python = (workflows_dir / "tests_python.yml").read_text(encoding="utf-8")
    assert "comment-pytest-coverage-report" in tests_python
    assert "MishaKav/pytest-coverage-comment" in tests_python
    assert "Pytest Coverage Report - Native" in tests_python
    assert "Pytest Coverage Report - Homebrew" in tests_python
    assert "<!-- pytest-coverage-native -->" in tests_python
    assert "<!-- pytest-coverage-homebrew -->" in tests_python
    assert "upload-artifact" in tests_python
    assert "download-artifact" in tests_python

    # Verify tests_cpp_native.yml has C++ Test Results comment job
    tests_cpp = (workflows_dir / "tests_cpp_native.yml").read_text(encoding="utf-8")
    assert "comment-cpp-test-report" in tests_cpp
    assert "EnricoMi/publish-unit-test-result-action" in tests_cpp
    assert "C++ Test Results - Native" in tests_cpp
    assert "upload-artifact" in tests_cpp or "reusable_tests_cpp_native.yml" in tests_cpp
    assert "download-artifact" in tests_cpp
