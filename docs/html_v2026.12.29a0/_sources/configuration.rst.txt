==========================
JSON Configuration Guide
==========================

Every setting in ``ezsnmp_data_logger`` — engine scheduling, ``ezsnmp`` SNMPv1/v2c/v3 credentials, MIB formatting flags, storage sinks, and cross-platform GUI preferences — is stored in a single JSON configuration document.

Generating Starter Templates & JSON Schema
==========================================

Use the CLI to generate ready-to-edit JSON files or inspect the Draft 2020-12 JSON Schema:

.. code-block:: bash

   ezsnmp-data-logger init-config --template minimal --output my_config.json
   ezsnmp-data-logger init-config --template demo --output demo.json
   ezsnmp-data-logger init-config --template snmpv3 --output snmpv3.json
   ezsnmp-data-logger init-config --template enterprise --output enterprise.json
   ezsnmp-data-logger schema > ezsnmp_data_logger.schema.json
   ezsnmp-data-logger validate --config my_config.json

Top-Level JSON Structure
========================

A configuration document contains four top-level JSON objects/arrays:

1. ``logger`` — Polling cadence (``poll_interval_ms``), bounded queue capacity (``queue_depth``), ``worker_threads``, ``stats_interval_ms``, optional ``max_cycles`` / ``run_duration_seconds``, and optional atomic ``status_file``.
2. ``duts`` — Array of Devices Under Test, each with ``name``, ``dut_ip``, ``enabled``, optional per-DUT ``poll_interval_ms``, an ``snmp`` object mapping all 24 ``ezsnmp::SessionBase`` parameters (``mode`` ``"ezsnmp"`` or ``"stub"``, ``version`` ``"1"``/``"2c"``/``"3"``, ``community``, ``port_number``, ``timeout_seconds``, ``retries``, SNMPv3 USM ``security_level``, ``security_username``, ``auth_protocol``, ``auth_passphrase``, ``privacy_protocol``, ``privacy_passphrase``, ``context``, ``load_mibs``, ``mib_directories``, ``print_oids_numerically``, etc.), and a ``metrics`` array.
3. ``sinks`` — Array of output sinks (``sqlite3``, ``csv``, ``jsonl``, ``psql``, ``prometheus``).
4. ``gui`` — Cross-platform GUI settings stored directly in JSON (``frontend``: ``"auto"`` | ``"tk"`` | ``"web"``, ``theme``: ``"dark"`` | ``"light"``, ``locale``: ``"en"`` | ``"es"``, optional ``locale_file``, ``window_width``, ``window_height``, ``refresh_interval_ms``, ``host``, ``port``, ``open_browser``, ``cli_executable``, ``max_log_lines``).

Metric Configuration (``duts[].metrics[]``)
===========================================

Each DUT entry contains a ``metrics`` array describing the SNMP OIDs to poll or write on every cycle:

- ``name`` (required, string) — Unique metric identifier within the DUT.
- ``oid`` (required, string) — Numeric or MIB-named SNMP OID (for example, ``"1.3.6.1.2.1.1.3.0"``).
- ``operation`` (string, default ``"get"``) — SNMP operation to execute: ``"get"``, ``"getnext"``, ``"walk"``, ``"bulkget"``, ``"bulkwalk"``, or ``"set"``. Note that ``"bulkget"`` and ``"bulkwalk"`` require SNMPv2c or SNMPv3 (rejected by validation when ``snmp.version`` is ``"1"``).
- ``max_repeaters`` (integer >= 1, default ``10``) — Maximum repetitions per PDU for ``"bulkget"`` and ``"bulkwalk"`` operations.
- ``set_type`` (string, default ``"s"``) — ASN.1 type code required when ``operation`` is ``"set"`` (for example, ``"s"`` for OctetString, ``"i"`` for Integer32, ``"u"`` for Unsigned32).
- ``set_value`` (string, default ``""``) — Value payload written when ``operation`` is ``"set"``.

Storage Sink Configurations (``sinks[]``)
=========================================

Every sink object accepts ``type`` (required) and ``enabled`` (boolean, default ``true``) plus sink-specific keys:

- **SQLite3** (``"sqlite3"``) — Embedded zero-dependency database sink:
  ``path`` (default ``"./data/logger.sqlite"``), ``commit_every_n`` (integer >= 1, default ``100``), and ``commit_every_ms`` (integer >= 1, default ``500``).
- **CSV** (``"csv"``) — Per-DUT comma-separated value files:
  ``dir`` (default ``"./data"``) and ``flush_every_n`` (integer >= 1, default ``64``).
- **JSON Lines** (``"jsonl"``) — Newline-delimited JSON files:
  ``dir`` (default ``"./data"``) and ``flush_every_n`` (integer >= 1, default ``64``).
- **PostgreSQL / TimescaleDB** (``"psql"``) — Relational time-series sink (requires ``libpq`` support at build time):
  ``conninfo`` (required when enabled, libpq connection string), ``batch_size`` (integer >= 1, default ``100``), ``reconnect_delay_ms`` (default ``2000``), and ``enable_timescaledb`` (boolean, default ``false``).
- **Prometheus Exporter** (``"prometheus"``) — Built-in HTTP ``/metrics`` endpoint:
  ``host`` (default ``"127.0.0.1"``), ``port`` (integer ``0``–``65535``, default ``9761``), and ``metric_prefix`` (non-empty string, default ``"ezsnmp"``).

Minimal Working Example
=======================

The following self-contained configuration (matching ``configs/minimal_stub.json``) runs five polling cycles against the built-in stub SNMP poller and writes telemetry to SQLite3:

.. code-block:: json

   {
     "logger": {
       "poll_interval_ms": 500,
       "queue_depth": 10000,
       "worker_threads": 2,
       "max_cycles": 5
     },
     "duts": [
       {
         "name": "demo-switch",
         "dut_ip": "127.0.0.1",
         "enabled": true,
         "snmp": {
           "mode": "stub",
           "version": "2c",
           "community": "public",
           "port_number": 161
         },
         "metrics": [
           {
             "name": "sysUpTime",
             "oid": "1.3.6.1.2.1.1.3.0",
             "operation": "get"
           },
           {
             "name": "sysName",
             "oid": "1.3.6.1.2.1.1.5.0",
             "operation": "get"
           }
         ]
       }
     ],
     "sinks": [
       {
         "type": "sqlite3",
         "enabled": true,
         "path": "./data/minimal.sqlite",
         "commit_every_n": 10,
         "commit_every_ms": 250
       }
     ],
     "gui": {
       "frontend": "auto",
       "theme": "dark"
     }
   }
