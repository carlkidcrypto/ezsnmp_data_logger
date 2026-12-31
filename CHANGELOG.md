Last Updated: 2026-12-31 05:45:28 UTC

# Changelog

<a name="v2026.12.29a0"></a>
## [v2026.12.29a0](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.12.20...v2026.12.29a0) (2026-12-30)

### Changes

#### Build System
- build(deps): bump the github-actions group with 3 updates ([#270](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/270))
- build(deps): bump the github-actions group with 3 updates ([#248](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/248))

#### Code Refactoring
- refactor(ci): collapse tests_python.yml onto reusable_tests_python.yml[@c83da38](https://github.com/c83da38) ([#261](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/261))
- refactor(ci): collapse ASan/desktop workflows, drop local build-wheels, bump shared-workflows to e81b0e5 ([#259](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/259))
- refactor(tools): delegate packaging & SWIG scripts to shared-workflows shims ([#260](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/260))
- refactor(tools): sync canonical prepare_sqlite3_amalgamation.py from shared-workflows[@8253c5e](https://github.com/8253c5e) ([#257](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/257))

#### Documentation Updates
- docs(readme): add Star History chart ([#264](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/264))
- docs(iter-5): add Doxygen comments to SqliteSink and PsqlSink public methods ([#241](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/241))
- docs(iter-4): add docstrings to StudioHttpServer, StudioRequestHandler, and LocaleManager ([#240](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/240))
- docs(iter-3): add docstrings to all public CliSubprocessBridge methods ([#239](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/239))
- docs(iter-2): document metric fields, sink options, and minimal JSON example ([#238](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/238))
- docs(iter-1): enforce 80-char line length in software_requirements.rst ([#237](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/237))
- docs: add versioned documentation for v2026.12.20 ([#234](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/234))

#### Maintenance
- chore(deps): bump third_party/ezsnmp to v2026.12.29a0 and Net-SNMP to 5.10.rc2 ([#274](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/274))
- chore(release): v2026.12.29a0 ([#271](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/271))
- chore(ci): bump shared-workflows to 8253c5e and remove unused build-distribution action ([#256](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/256))
- chore(ci): bump carlkidcrypto/shared-workflows to 15a01813136d ([#249](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/249))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#233](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/233))

---

<a name="v2026.12.20"></a>
## [v2026.12.20](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.12.16b0...v2026.12.20) (2026-12-20)

### Changes

#### Bug Fixes
- fix(docs): rename .github/README.md to .github/AI_TOOLING.md so GitHub renders root README ([#221](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/221))

#### Documentation Updates
- docs: fix inaccurate CLI flags/templates and document install-shortcuts and schema ([#223](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/223))
- docs: add versioned documentation for v2026.12.16b0 ([#210](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/210))

#### Features
- feat(ci): add compile-time ASan/UBSan POC for C++ tests ([#226](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/226)) ([#227](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/227))
- feat(shortcuts): add install-shortcuts CLI subcommand for Windows Desktop/Start Menu icons ([#220](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/220))

#### Maintenance
- chore(release): prepare stable release v2026.12.20 and bump ezsnmp to 2026.12.19 ([#232](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/232))
- chore(aw): upgrade gh-aw to v1.4.8 and recompile agentic workflows ([#222](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/222))
- chore(tools): prune superseded tools/install_desktop_launcher.py ([#214](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/214))
- chore(ci): bump shared-workflows SHA to e3c8f17 ([#213](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/213))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#209](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/209))

---

<a name="v2026.12.16b0"></a>
## [v2026.12.16b0](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.29...v2026.12.16b0) (2026-12-16)

### Changes

#### Apply
- Apply filtered changes ([#147](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/147))

#### Bug Fixes
- fix(sonar): resolve all 5 open SonarQube vulnerabilities and code smells ([#206](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/206))
- fix(macos): pass openssl[@3](https://github.com/3) PKG_CONFIG_PATH to net-snmp configure ([#199](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/199))
- fix(macos): pin OPENSSL_ROOT_DIR to openssl[@3](https://github.com/3) to avoid OpenSSL 3/4 mismatch ([#198](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/198))

#### Build System
- build(deps): bump actions/attest-build-provenance ([#197](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/197))
- build(deps): bump github/gh-aw-actions/setup-cli ([#163](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/163))
- build(deps): bump the github-actions group with 3 updates ([#149](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/149))

#### Continuous Integration
- ci(dry): bump shared-workflows to 8547acd and enable validate-repo-configs ([#190](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/190))
- ci(dry): wire shared-workflows update-versioned-docs action in sphinx_build.yml ([#187](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/187))
- ci(integration): add post-publish vanilla OS wheel integration tests and README badges ([#150](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/150))

#### Documentation Updates
- docs(windows): add Windows 11 install guide, SHA256SUMS, provenance attestations, and GPG signing ([#164](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/164))
- docs: add versioned documentation for v2026.11.29 ([#139](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/139))

#### Features
- feat(windows): add Windows Store MSIX packaging alongside existing desktop artifacts ([#165](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/165))

#### Maintenance
- chore(release): bump ezsnmp_data_logger to v2026.12.16b0 and ezsnmp to v2026.12.16b0 ([#203](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/203))
- chore(ci): bump shared-workflows SHA and remove duplicate scripts ([#201](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/201))
- chore(sonar): include tests and release_tools in SonarCloud analysis ([#194](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/194))
- chore(release): migrate release_tools/release.sh to shared-workflows shim ([#193](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/193))
- chore(ci): migrate NuGet workflow to shared-workflows reusable_nuget_publish ([#192](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/192))
- chore(dry): wave 3 — bump shared-workflows to a4fd4c8 and prune duplicated scripts ([#191](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/191))
- chore(dry): prune drifted local agents and shared-workflows-covered skills ([#186](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/186))
- chore(ci): bump carlkidcrypto/shared-workflows to ecdb36b050d7 ([#182](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/182))
- chore(ci): bump carlkidcrypto/os-specific-runner to v2026.12.10-beta.0 (8ff6636) ([#178](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/178))
- chore(ci): bump carlkidcrypto/shared-workflows to f63a49428469 ([#175](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/175))
- chore(release): bump version to 2026.12.10b0 ([#174](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/174))
- chore(ci): bump shared-workflows SHA to 1ab790b ([#168](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/168))
- chore(python): sync supported Python versions to 3.11-3.15 ([#155](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/155))
- chore(aw): run gh aw upgrade and recompile lock files ([#145](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/145))
- chore(ci): bump carlkidcrypto/shared-workflows pin to ccb67b7 ([#143](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/143))
- chore(ci): bump carlkidcrypto/os-specific-runner to v2026.11.30-beta.0 ([#142](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/142))
- chore(ci): bump carlkidcrypto/shared-workflows pin to dd52702 ([#141](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/141))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#138](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/138))

---

<a name="v2026.11.29"></a>
## [v2026.11.29](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.24b0...v2026.11.29) (2026-11-30)

### Changes

#### Continuous Integration
- ci(screenshots): gate PR runs on source code changes via check-source-changes ([#137](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/137))

#### Documentation Updates
- docs(readme): group distribution versions, downloads, and status badges ([#126](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/126))
- docs: add versioned documentation for v2026.11.24b0 ([#121](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/121))

#### Features
- feat(tests): add Web Studio GUI screenshot capture tests and CI artifact upload ([#134](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/134))
- feat(deps): track ezsnmp as git submodule under third_party/ezsnmp (v2026.11.28) ([#133](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/133))

#### Maintenance
- chore(release): prepare formal production release v2026.11.29 ([#135](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/135))
- chore(ci): bump carlkidcrypto/shared-workflows to f1f9056d69ad ([#125](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/125))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#120](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/120))

---

<a name="v2026.11.24b0"></a>
## [v2026.11.24b0](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.22b0...v2026.11.24b0) (2026-11-25)

### Changes

#### Bug Fixes
- fix(ci): run NuGet OIDC publish caller-side and harden C# native runtime linking ([#111](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/111))

#### Build System
- build(deps): bump peter-evans/create-or-update-comment ([#110](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/110))

#### Documentation Updates
- docs: add versioned documentation for v2026.11.22b0 ([#106](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/106))

#### Maintenance
- chore(release): prepare beta release v2026.11.24b0 ([#113](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/113))
- chore(ci): bump shared-workflows to eeefdd5 ([#112](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/112))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#105](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/105))

---

<a name="v2026.11.22b0"></a>
## [v2026.11.22b0](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.18.1...v2026.11.22b0) (2026-11-23)

### Changes

#### Bug Fixes
- fix(windows): harden standalone DLL bundling, frozen GUI, BOM parsing, and CI ([#92](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/92))
- fix(gui): avoid read-only '/' config crash in macOS app launcher ([#91](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/91))

#### Documentation Updates
- docs(srs): update software requirements for DLL bundling, frozen GUI config, MacPorts removal, and PyPI OIDC ([#102](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/102))
- docs(readme): add TestPyPI version badge ([#101](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/101))
- docs: add versioned documentation for v2026.11.18.1 ([#77](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/77))

#### Maintenance
- chore(release): bump version to 2026.11.22b0 ([#98](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/98))
- chore: remove unused MacPorts /opt/local fallback in prepare_macos_netsnmp.sh ([#99](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/99))
- chore(ci): bump shared-workflows to 22f04e2 and add caller-side PyPI OIDC publish ([#97](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/97))
- chore(ci): adopt shared-workflows Tier 2 & 3 DRY actions and gh-aw fragments ([#88](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/88))
- chore(ci): adopt shared-workflows Tier 1 DRY actions and reusable workflows ([#87](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/87))
- chore(ci): migrate npm, NuGet, WinGet, and Sphinx workflows to shared-workflows ([#80](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/80))
- chore(ci): migrate PyPI and TestPyPI workflows to reusable_pypi_publish ([#79](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/79))
- chore(ci): bump shared-workflows refs and migrate clang-format and codecov ([#78](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/78))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#76](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/76))

---

<a name="v2026.11.18.1"></a>
## [v2026.11.18.1](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.18...v2026.11.18.1) (2026-11-18)

### Changes

#### Documentation Updates
- docs: add versioned documentation for v2026.11.18 ([#70](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/70))

#### Maintenance
- chore(release): bump version to 2026.11.18.1 ([#75](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/75))
- chore(ci): bump shared-workflows SHA to 88de7dd ([#72](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/72))
- chore(ci): bump shared-workflows SHA to 7be5e77 ([#71](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/71))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#69](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/69))

---

<a name="v2026.11.18"></a>
## [v2026.11.18](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.17...v2026.11.18) (2026-11-18)

### Changes

#### Bug Fixes
- fix(ci): fix Windows NuGet OpenSSL linking, immutable release asset upload, and npm OIDC auth ([#67](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/67))

#### Documentation Updates
- docs: add versioned documentation for v2026.11.17 ([#66](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/66))

#### Maintenance
- chore(release): bump version to 2026.11.18 ([#68](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/68))

#### Updates & Improvements
- [changelog] Update CHANGELOG.md ([#65](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/65))

---

<a name="v2026.11.17"></a>
## [v2026.11.17](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.9...v2026.11.17) (2026-11-17)

### Changes

#### Apply
- Apply filtered changes ([#56](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/56))
- Apply filtered changes ([#54](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/54))
- Apply filtered changes ([#50](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/50))

#### Build System
- build(deps): bump the github-actions group with 2 updates ([#61](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/61))
- build(deps): bump the github-actions group with 7 updates ([#51](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/51))

#### Documentation Updates
- docs: fix alpha/beta wording in HOWTOAI ([#55](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/55))
- docs: standardize README status badges to 4-row flat-square layout ([#60](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/60))
- docs: fix RST inline literals in HOWTOAI ([#53](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/53))
- docs: add versioned documentation for v2026.11.9 ([#48](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/48))

#### Maintenance
- chore(release): bump version to 2026.11.17 ([#64](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/64))
- chore(ci): adopt carlkidcrypto/shared-workflows ([#63](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/63))
- chore(deps): bump ezsnmp dependency to v2026.11.15b0 ([#62](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/62))
- chore(ci): recompile agentic workflows with gh-aw v1.2.2 ([#58](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/58))
- chore(changelog): standardize git-chglog config, template, and auto-changelog workflow ([#57](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/57))
- chore(deps): bump ezsnmp dependency to v2026.11.9b0 ([#52](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/52))
- chore(docs): update changelog ([#49](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/49))

---

<a name="v2026.11.9"></a>
## [v2026.11.9](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.7...v2026.11.9) (2026-11-09)

### Changes

#### Bug Fixes
- fix(security): resolve SonarCloud security vulnerabilities and quality gate findings ([#45](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/45))

#### Documentation Updates
- docs: add versioned documentation for v2026.11.7 ([#37](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/37))

#### Features
- feat(build): standardize and compile against Net-SNMP 5.10 across native backends and workflows ([#44](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/44))
- feat(github): add AI-assisted issue templates and mark winget as FUTURE/WIP ([#43](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/43))
- feat(ci): configure Codecov test coverage uploads for Python and C++ native suites ([#39](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/39))
- feat(agentics): sync agentic workflows, custom agents, and skills with desktop release upload fix ([#38](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/38))

#### Maintenance
- chore(release): bump version to 2026.11.9 and synchronize release touchpoints ([#46](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/46))

#### Tests
- test(coverage): achieve 100% test coverage across supported languages and pin Codecov action ([#40](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/40))

---

<a name="v2026.11.7"></a>
## [v2026.11.7](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.6.1...v2026.11.7) (2026-11-07)

### Changes

#### Bug Fixes
- fix(ci): decouple desktop release asset upload and bump version to 2026.11.7 ([#36](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/36))

#### Documentation Updates
- docs: add versioned documentation for v2026.11.6.1 ([#35](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/35))

---

<a name="v2026.11.6.1"></a>
## [v2026.11.6.1](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.6...v2026.11.6.1) (2026-11-06)

### Changes

#### Bug Fixes
- fix(ci): standardize sphinx docs workflow on Python 3.14, pip caching, and targeted PR creation ([#32](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/32))

#### Features
- feat(desktop): add standalone Windows EXE, macOS DMG, and Linux DEB/RPM packaging ([#31](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/31))

#### Maintenance
- chore(release): bump version to 2026.11.6.1 for standalone desktop distributions and ecosystem parity ([#34](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/34))

---

<a name="v2026.11.6"></a>
## [v2026.11.6](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.5.2...v2026.11.6) (2026-11-06)

### Changes

#### Bug Fixes
- fix(ci): align npm workflow with purpleair-matterbridge OIDC parity and bump version to 2026.11.6 ([#30](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/30))

---

<a name="v2026.11.5.2"></a>
## [v2026.11.5.2](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.5.1...v2026.11.5.2) (2026-11-06)

### Changes

#### Bug Fixes
- fix(ci): ensure npm CLI >= 11 in active toolcache and remove conflicting registry-url for OIDC publishing ([#29](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/29))

---

<a name="v2026.11.5.1"></a>
## [v2026.11.5.1](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.5...v2026.11.5.1) (2026-11-05)

### Changes

#### Bug Fixes
- fix(ci): upgrade npm to latest, remove dotnet cache error, bump version to 2026.11.5.1, and update ezsnmp to v2026.11.4a0 ([#28](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/28))

---

<a name="v2026.11.5"></a>
## [v2026.11.5](https://github.com/carlkidcrypto/ezsnmp_data_logger/compare/v2026.11.3...v2026.11.5) (2026-11-05)

### Changes

#### Bug Fixes
- fix(ci): fix C# native compilation and publish gating across ecosystems ([#23](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/23))

#### Documentation Updates
- docs: add versioned documentation for v2026.11.3 ([#22](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/22))

#### Features
- feat(ci): add NuGet OIDC Trusted Publishing authentication and environment binding ([#26](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/26))
- feat(npm): mimic purpleair-matterbridge with OIDC trusted publishing and provenance ([#24](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/24))

#### Maintenance
- chore(release): bump version to 2026.11.5 and optimize npm/nuget CI pipelines ([#27](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/27))

#### Performance Improvements
- perf(ci): enable npm dependency caching and parallel native addon compilation ([#25](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/25))

---

<a name="v2026.11.3"></a>
## v2026.11.3 (2026-11-04)

### Changes

#### Bug Fixes
- fix(ci): enable skip-existing for PyPI and TestPyPI publishing workflows ([#18](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/18))
- fix(ci): pre-provision third_party/ezsnmp in pypi workflows and add clone retries ([#17](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/17))
- fix(ci): fix cibuildwheel distribution repairs and remove invalid in-tree test command ([#15](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/15))
- fix(docs): add .nojekyll and sphinx.ext.githubpages for GitHub Pages deployment ([#9](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/9))
- fix(ci): allow graceful fallback when GitHub Pages is not enabled ([#2](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/2))

#### Build System
- build(deps): bump the python-dependencies group across 1 directory with 2 updates ([#12](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/12))
- build(deps): bump the github-actions group across 1 directory with 9 updates ([#13](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/13))

#### Continuous Integration
- ci: trigger test pypi deployment on main with smart change detection ([#20](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/20))
- ci: implement smart workflow triggers and os-specific runner consolidation ([#16](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/16))
- ci: configure sonarqube cloud automatic analysis and quality gate exclusions ([#14](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/14))
- ci: configure dependabot for github actions, python, npm, nuget, and go ([#10](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/10))
- ci(publish): add NuGet and WinGet deployment pipelines and manifest generator ([#8](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/8))
- ci(publish): add PyPI, TestPyPI, and npm release distribution pipelines ([#7](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/7))

#### Features
- feat(gui): make plotted telemetry fields selectable and add multi-OS install & CLI/GUI guides ([#6](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/6))
- feat(gui): add custom branding icons, favicons, and OS application launchers ([#5](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/5))
- feat(gui): adopt key-centric locale.json format with English baseline ([#4](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/4))
- feat(gui): externalize UI strings to locale.json with multi-language support ([#3](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/3))
- feat: self-contained C++17 ezsnmp_data_logger (v2026.11.1a0) with SWIG bindings, CLI & cross-platform GUI ([#1](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/1))

#### Initial Setup
- Initial commit

#### Maintenance
- chore(release): bump version to 2026.11.3 for formal Python release ([#21](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/21))

#### Performance Improvements
- perf(ci): enable multi-core compilation, build[uv], and C++ object caching ([#19](https://github.com/carlkidcrypto/ezsnmp_data_logger/issues/19))

---

