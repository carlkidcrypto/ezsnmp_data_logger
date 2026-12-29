===================
EzSnmp Data Logger
===================

|Tests C++ Native| |Tests Python + GUI| |SWIG 4 Languages| |Black| |Clang-format| |Sphinx Docs|

|Codecov| |Quality Gate Status| |Security Rating| |Maintainability Rating|

|PyPI Version| |PyPI Downloads| |PyPI Distributions| |PyPI Wheel Integration| |TestPyPI Version| |TestPyPI Distributions| |TestPyPI Wheel Integration|

|npm Version| |npm Downloads| |npm Distributions|

|NuGet Version| |NuGet Downloads| |NuGet Distributions|

|WinGet Distributions| |Desktop Downloads| |Desktop Distributions|

|Python Versions| |License|

.. |Tests C++ Native| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/tests_cpp_native.yml?style=flat-square&label=Tests+C%2B%2B+Native
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/tests_cpp_native.yml
.. |Tests Python + GUI| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/tests_python.yml?style=flat-square&label=Tests+Python+%2B+GUI
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/tests_python.yml
.. |SWIG 4 Languages| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/swig_multilang.yml?style=flat-square&label=SWIG+4+Languages
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/swig_multilang.yml
.. |Black| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/black.yml?style=flat-square&label=Black
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/black.yml
.. |Clang-format| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/clang_format.yml?style=flat-square&label=Clang-format
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/clang_format.yml
.. |Sphinx Docs| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/sphinx_build.yml?style=flat-square&label=Sphinx+Docs
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/sphinx_build.yml
.. |Codecov| image:: https://img.shields.io/codecov/c/github/carlkidcrypto/ezsnmp_data_logger/main?style=flat-square&label=Codecov
    :target: https://codecov.io/gh/carlkidcrypto/ezsnmp_data_logger
.. |Quality Gate Status| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_ezsnmp_data_logger&metric=alert_status
    :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_ezsnmp_data_logger
    :alt: Quality Gate Status
.. |Security Rating| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_ezsnmp_data_logger&metric=security_rating
    :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_ezsnmp_data_logger
    :alt: Security Rating
.. |Maintainability Rating| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_ezsnmp_data_logger&metric=sqale_rating
    :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_ezsnmp_data_logger
    :alt: Maintainability Rating
.. |PyPI Version| image:: https://img.shields.io/pypi/v/ezsnmp-data-logger?style=flat-square
    :target: https://pypi.org/project/ezsnmp-data-logger/
.. |TestPyPI Version| image:: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ftest.pypi.org%2Fpypi%2Fezsnmp-data-logger%2Fjson&query=%24.info.version&label=TestPyPI&style=flat-square&color=blue
    :target: https://test.pypi.org/project/ezsnmp-data-logger/
.. |PyPI Downloads| image:: https://img.shields.io/pypi/dm/ezsnmp-data-logger?style=flat-square
    :target: https://pypi.org/project/ezsnmp-data-logger/
.. |npm Version| image:: https://img.shields.io/npm/v/ezsnmp-data-logger?style=flat-square
    :target: https://www.npmjs.com/package/ezsnmp-data-logger
.. |npm Downloads| image:: https://img.shields.io/npm/dm/ezsnmp-data-logger?style=flat-square
    :target: https://www.npmjs.com/package/ezsnmp-data-logger
.. |NuGet Version| image:: https://img.shields.io/nuget/v/EzSnmpDataLogger?style=flat-square
    :target: https://www.nuget.org/packages/EzSnmpDataLogger
.. |NuGet Downloads| image:: https://img.shields.io/nuget/dt/EzSnmpDataLogger?style=flat-square
    :target: https://www.nuget.org/packages/EzSnmpDataLogger
.. |PyPI Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_to_pypi.yml?style=flat-square&label=PyPI+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_to_pypi.yml
.. |PyPI Wheel Integration| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/integration_tests_pypi_wheels.yml?style=flat-square&label=PyPI+Wheel+Integration
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/integration_tests_pypi_wheels.yml
.. |TestPyPI Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_to_test_pypi.yml?style=flat-square&label=TestPyPI+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_to_test_pypi.yml
.. |TestPyPI Wheel Integration| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/integration_tests_test_pypi_wheels.yml?style=flat-square&label=TestPyPI+Wheel+Integration
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/integration_tests_test_pypi_wheels.yml
.. |npm Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_to_npm.yml?style=flat-square&label=npm+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_to_npm.yml
.. |NuGet Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_to_nuget.yml?style=flat-square&label=NuGet+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_to_nuget.yml
.. |WinGet Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_to_winget.yml?style=flat-square&label=WinGet+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_to_winget.yml
.. |Desktop Downloads| image:: https://img.shields.io/github/downloads/carlkidcrypto/ezsnmp_data_logger/total?style=flat-square&label=Desktop+Downloads
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/releases
.. |Desktop Distributions| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/ezsnmp_data_logger/build_and_publish_desktop_apps.yml?style=flat-square&label=Desktop+Distributions
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/actions/workflows/build_and_publish_desktop_apps.yml
.. |Python Versions| image:: https://img.shields.io/pypi/pyversions/ezsnmp-data-logger?style=flat-square
    :target: https://pypi.org/project/ezsnmp-data-logger/
.. |License| image:: https://img.shields.io/github/license/carlkidcrypto/ezsnmp_data_logger?style=flat-square
    :target: https://github.com/carlkidcrypto/ezsnmp_data_logger/blob/main/LICENSE

Introduction
------------

**EzSnmp Data Logger** (``ezsnmp_data_logger``) is a **self-contained**, portable **C++17** SNMP telemetry collection and storage package built directly on top of `EzSnmp <https://github.com/carlkidcrypto/ezsnmp>`_ (standardized on the **CalSemVer** release stream ``ezsnmp>=2026.12.19``).

Every distributed language package—**Python**, **JavaScript (Node.js N-API)**, **C# (.NET 8+)**, and **Go (cgo)**—is built to be **100% self-contained** so end users never have to install extra native libraries (Net-SNMP, OpenSSL, SQLite3, or SWIG).

Key Highlights
--------------

1. **Powered by EzSnmp ("net-snmp" Layer — CalSemVer Standardized):**
   Uses ``ezsnmp``'s C++17 ``SessionBase`` and ``Result`` classes (`v2026.12.19`) to execute SNMPv1, SNMPv2c, and SNMPv3 (``noAuthNoPriv``, ``authNoPriv``, ``authPriv``) ``get``, ``getnext``, ``walk``, ``bulkget``, ``bulkwalk``, and ``set`` operations against Devices Under Test (DUTs), normalizing returned bindings into typed telemetry records.
2. **Self-Contained Packages Across All 4 SWIG Target Languages:**
   Statically embeds the public-domain **SQLite3** C amalgamation directly into every binary and bundles/relocates **Net-SNMP 5.10 + OpenSSL** runtime libraries inside **Python** (`cibuildwheel`), **JavaScript / Node.js N-API** (`bindings/javascript/`), **C# / .NET** (`bindings/csharp/`), and **Go** (`bindings/go/`) packages—zero external system libraries required by users!
3. **Multi-Sink Telemetry Persistence:**
   Decouples network polling from storage via a bounded queue and fans out batches to embedded **SQLite3 (WAL)**, **CSV**, **JSONL**, **PostgreSQL / TimescaleDB**, and a built-in **Prometheus HTTP** exporter (``/metrics``).
4. **100% JSON Configuration:**
   Every engine setting, DUT target, ``ezsnmp`` ``SessionBase`` parameter, storage sink, CLI option, and GUI preference lives in RFC-8259 JSON (see ``configs/``).
5. **CLI + Behind-the-Scenes Cross-Platform GUI (Linux / macOS / Windows):**
   Ships both ``ezsnmp-data-logger`` for terminal/automation workflows and two zero-external-dependency cross-platform GUIs (**Native ``tkinter.ttk`` Desktop Studio** and **Browser Web Studio**) that interact strictly with the CLI behind the scenes via subprocess + JSON, complete with a live **CLI Command Audit Log**.

Architecture Overview
---------------------

.. code-block:: text

   +-----------------------------------------------------------------------+
   |  JSON Configuration (configs/*.json)                                  |
   |  logger + duts (ezsnmp SessionBase params) + sinks + gui              |
   +-----------------------------------+-----------------------------------+
                                       |
      +--------------------------------+--------------------------------+
      |                                |                                |
      v                                v                                v
   +------------------+   +-------------------------+   +------------------+
   | Cross-Platform   |   |  ezsnmp-data-logger CLI |   | 4 Self-Contained |
   | GUIs (Tk & Web)  |-->|  init/validate/run/once |   | SWIG Packages:   |
   | Linux/macOS/Win  |   |  probe/request/set/...  |   | Python, Node.js, |
   | (via CLI --json) |   +------------+------------+   | C#, Go           |
   +------------------+                |                +--------+---------+
                                       +------------+------------+
                                                    |
                                                    v
                                  +----------------------------------+
                                  | Self-Contained C++17 Engine      |
                                  |  EzSnmpPoller (ezsnmp::Session)  |
                                  |  -> BoundedQueue<Batch>          |
                                  |  -> Embedded SQLite3 / CSV /     |
                                  |     JSONL / PostgreSQL / Prom    |
                                  +----------------------------------+

Installation
------------

``ezsnmp_data_logger`` distributes **100% self-contained** desktop application bundles, installers, and binary wheels for **macOS**, **Windows**, and **Linux** (both ``manylinux`` and ``musllinux``). Users **never need to install external Net-SNMP, OpenSSL, or SQLite3 libraries**.

Standalone Desktop Applications (No Python Required)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- **macOS Disk Image (.dmg):** Download ``EzSnmpDataLogger-macOS-arm64.dmg`` from `GitHub Releases <https://github.com/carlkidcrypto/ezsnmp_data_logger/releases>`__, mount, and drag **EzSnmpDataLogger.app** to ``/Applications``.
- **Windows Setup Installer (.exe):** Download ``EzSnmpDataLogger-Windows-x64-Setup.exe`` from `GitHub Releases <https://github.com/carlkidcrypto/ezsnmp_data_logger/releases>`__ (WinGet community package distribution via ``winget install carlkidcrypto.EzSnmpDataLogger`` is currently marked as **FUTURE / WIP** pending credentials setup).

- **Windows Portable (.exe / .zip):** Download portable ``EzSnmpDataLogger-Windows-x64.exe`` or ``EzSnmpDataLogger-Windows-x64.zip``.
- **Linux Packages (.deb & .rpm):** Download ``EzSnmpDataLogger-Linux-x86_64.deb`` (Ubuntu/Debian) or ``EzSnmpDataLogger-Linux-x86_64.rpm`` (Fedora/RHEL/openSUSE) from `GitHub Releases <https://github.com/carlkidcrypto/ezsnmp_data_logger/releases>`__, or extract portable ``EzSnmpDataLogger-Linux-x86_64.tar.gz``.

pip Package Installation
~~~~~~~~~~~~~~~~~~~~~~~~

macOS (Apple Silicon & Intel)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   python3 -m pip install --upgrade pip
   python3 -m pip install "ezsnmp-data-logger>=2026.12.29a0"

   # Install native macOS Application Launcher in ~/Applications with Retina icon:
   ezsnmp-data-logger-gui --install-launcher

Windows (Windows 10 / 11 / Server)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: powershell

   py -m pip install --upgrade pip
   py -m pip install "ezsnmp-data-logger>=2026.12.29a0"

   # Install Windows desktop launcher shortcut with custom icon:
   ezsnmp-data-logger-gui --install-launcher

Linux (Ubuntu, Debian, Fedora, RHEL, Arch, Alpine)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   python3 -m pip install --upgrade pip
   python3 -m pip install "ezsnmp-data-logger>=2026.12.29a0"

   # Install desktop launcher (.desktop) in ~/.local/share/applications/:
   ezsnmp-data-logger-gui --install-launcher

Multi-Language Package Installation (npm, NuGet, Go)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In addition to Python wheels and standalone Desktop apps, ``ezsnmp_data_logger`` ships self-contained SWIG 4.x packages for **JavaScript/Node.js**, **C#/.NET**, and **Go**:

**JavaScript / Node.js (npm)**

.. code-block:: bash

   npm install ezsnmp-data-logger

.. code-block:: javascript

   const edl = require("ezsnmp-data-logger");

   console.log(edl.version(), edl.build_info());

**C# / .NET (NuGet)**

.. code-block:: bash

   dotnet add package EzSnmpDataLogger

.. code-block:: csharp

   using EzSnmpDataLogger;

   Console.WriteLine(ezsnmp_data_logger.version());

**Go (cgo module)**

.. code-block:: bash

   go get github.com/carlkidcrypto/ezsnmp_data_logger/bindings/go

.. code-block:: go

   import edl "github.com/carlkidcrypto/ezsnmp_data_logger/bindings/go"

   fmt.Println(edl.Version())

CLI Usage Reference
-------------------

The ``ezsnmp-data-logger`` CLI provides unified access to the C++17 telemetry engine. Passing ``--json`` outputs structured JSON for scripting and automation.

.. code-block:: bash

   # 1. Generate starter JSON configuration template ('minimal', 'demo', 'enterprise', or 'snmpv3')
   ezsnmp-data-logger init-config --template demo --output configs/my_lab.json

   # 2. Validate configuration syntax, schema, and SNMP credentials
   ezsnmp-data-logger validate --config configs/my_lab.json --json

   # 3. Probe all configured DUTs for network reachability (non-destructive)
   ezsnmp-data-logger probe --config configs/my_lab.json --json

   # 4. Run an on-demand SNMP GET / WALK / BULKWALK query
   ezsnmp-data-logger request --config configs/my_lab.json \
       --dut edge-router-01 --op walk --oid 1.3.6.1.2.1.1 --json

   # 5. Run an on-demand SNMP SET operation (ASN.1 types: i, u, s, x, d, n, o, t, a)
   ezsnmp-data-logger set --config configs/my_lab.json \
       --dut edge-router-01 --oid 1.3.6.1.2.1.1.4.0 --type s --value "admin@example.com" --json

   # 6. Run a single polling cycle across all DUTs and exit
   ezsnmp-data-logger run --config configs/my_lab.json --once --json

   # 7. Run continuous polling loop with streaming NDJSON event output (or cap with --max-cycles / --duration)
   ezsnmp-data-logger run --config configs/my_lab.json --json

   # 8. Query recent stored telemetry rows from SQLite3, CSV, or JSONL sinks
   ezsnmp-data-logger inspect --config configs/my_lab.json --limit 25 --json

   # 9. Inspect compiled capabilities and version
   ezsnmp-data-logger version --json

Cross-Platform GUI Usage (Desktop & Web Studio)
-----------------------------------------------

``ezsnmp_data_logger`` includes two zero-external-dependency GUI frontends that interact strictly with the CLI behind the scenes:

- **Native Desktop Studio (**``tkinter.ttk``**):** Native Aqua (macOS), Win32 (Windows), and X11/Wayland (Linux) application with custom window titlebar icons, dynamic macOS Dock icon, real-time Canvas charts, and **interactive selectable series filtering (Select All, Clear All, and auto-rescaling Y-axis)**.
- **Browser Web Studio (**``HTML5/SVG``**):** Lightweight browser-based studio running on standard-library HTTP server, featuring custom vector SVG favicons and responsive series filter chips.

.. code-block:: bash

   # Auto-detects display: launches native Desktop Tkinter window or Browser Studio
   ezsnmp-data-logger gui --config configs/example.json

   # Force Native Desktop Tkinter Studio
   ezsnmp-data-logger-gui --config configs/example.json --frontend tk

   # Force Browser Web Studio on http://127.0.0.1:8765
   ezsnmp-data-logger-gui --config configs/example.json --frontend web --port 8765

   # Run on a headless remote server (bind to all interfaces without popping browser)
   ezsnmp-data-logger-gui --config configs/example.json --frontend web --host 0.0.0.0 --port 8765 --no-browser

   # Switch language (e.g. Spanish 'es' or custom locale JSON)
   ezsnmp-data-logger-gui --config configs/example.json --locale es

Generate SWIG Bindings (Python, Node.js, C#, Go)
------------------------------------------------

.. code-block:: bash

   python3 tools/generate_swig_bindings.py --out-dir build/swig_generated

How to Support This Project?
----------------------------

.. image:: https://raw.githubusercontent.com/carlkidcrypto/ezsnmp/main/images/buy_me_a_coffee.png
    :alt: Buy Me A Coffee

`Use this link to buy me a coffee! <https://www.buymeacoffee.com/carlkidcrypto>`__

Documentation & Contributing
----------------------------

* **Full Documentation:** `EzSnmp Data Logger Docs <https://carlkidcrypto.github.io/ezsnmp_data_logger/>`_
* **Software Requirements:** ``sphinx_docs_build/source/software_requirements.rst``
* **AI Contribution Guide:** Please read `HOWTOAI.rst <HOWTOAI.rst>`_ before contributing with AI coding assistants.

Windows 11 Installation & Release Verification
----------------------------------------------

Windows 11 **Smart App Control** or **SmartScreen** may block unsigned ``.exe`` installers downloaded from GitHub Releases. If you encounter ``An Application Control policy has blocked this file``, install the prebuilt Windows wheel directly via Python (no compilers or external Net-SNMP/OpenSSL libraries required):

.. code-block:: powershell

   py -3.13 -m venv "$env:USERPROFILE\.ezsnmp-data-logger-venv"
   & "$env:USERPROFILE\.ezsnmp-data-logger-venv\Scripts\python.exe" -m pip install --upgrade pip
   & "$env:USERPROFILE\.ezsnmp-data-logger-venv\Scripts\python.exe" -m pip install ezsnmp-data-logger

   # Create Windows Desktop & Start Menu icons (Smart App Control-safe via pythonw.exe)
   & "$env:USERPROFILE\.ezsnmp-data-logger-venv\Scripts\python.exe" -m ezsnmp_data_logger.cli install-shortcuts

   # Or launch the Desktop GUI (Tkinter) / Web Studio directly via signed python.exe
   New-Item -ItemType Directory -Force -Path "$env:APPDATA\EzSnmpDataLogger" | Out-Null
   Set-Location "$env:APPDATA\EzSnmpDataLogger"
   & "$env:USERPROFILE\.ezsnmp-data-logger-venv\Scripts\python.exe" -m ezsnmp_data_logger.cli gui --frontend tk

Verifying Downloaded Release Artifacts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Every GitHub Release publishes ``SHA256SUMS.txt``, GitHub SLSA Build Provenance Attestations, and (when configured) a detached GPG signature ``SHA256SUMS.txt.asc``:

.. code-block:: powershell

   # 1. Verify SHA-256 checksum on Windows PowerShell
   Get-FileHash .\EzSnmpDataLogger-Windows-x64-Setup.exe -Algorithm SHA256

   # 2. Verify GitHub Build Provenance Attestation (requires GitHub CLI `gh`)
   gh attestation verify .\EzSnmpDataLogger-Windows-x64-Setup.exe --owner carlkidcrypto

   # 3. Verify GPG signature (when SHA256SUMS.txt.asc is present)
   gpg --verify SHA256SUMS.txt.asc SHA256SUMS.txt

License
-------

EzSnmp Data Logger is released under the **MIT** license. Please see `LICENSE <LICENSE>`__ for details.

Star History
------------

.. image:: https://api.star-history.com/chart?repos=carlkidcrypto/ezsnmp_data_logger&type=date&legend=bottom-right
   :alt: Star History Chart
   :target: https://www.star-history.com/?repos=carlkidcrypto%2Fezsnmp_data_logger&type=date&legend=bottom-right
