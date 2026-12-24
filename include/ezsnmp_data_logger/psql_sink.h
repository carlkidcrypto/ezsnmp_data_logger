#pragma once

#ifndef SWIG

#include <cstdint>
#include <string>
#include <unordered_map>
#include <vector>

#include "ezsnmp_data_logger/config.h"
#include "ezsnmp_data_logger/sink.h"

struct pg_conn;

namespace ezsnmp_data_logger {

/**
 * @brief PostgreSQL / TimescaleDB storage sink with prepared statements and auto-reconnect.
 */
class PsqlSink : public ISink {
  public:
   /**
    * @brief Connect to PostgreSQL, initialize the schema, and prepare insert statements.
    * @param cfg Sink configuration supplying ``psql_conninfo``, ``psql_batch_size``,
    *            ``psql_reconnect_delay_ms``, and ``psql_enable_timescaledb``.
    * @throws SinkError If ``libpq`` support is not compiled in, ``psql_conninfo`` is empty,
    *                   or the initial database connection/DDL fails.
    */
   explicit PsqlSink(SinkConfig const& cfg);

   /**
    * @brief Flush any buffered samples and close the PostgreSQL connection.
    */
   ~PsqlSink() override;

   /**
    * @brief Buffer samples from a polled batch and flush when ``psql_batch_size`` is reached.
    * @param batch Timestamped batch of SNMP samples to persist.
    * @throws SinkError If reconnecting or executing the batch transaction fails.
    */
   void write(Batch const& batch) override;

   /**
    * @brief Commit all currently buffered samples to PostgreSQL immediately.
    */
   void flush() override;

   /**
    * @brief Flush buffered samples and release the ``libpq`` connection handle.
    */
   void close() override;

   /**
    * @brief Return the sink type identifier (``"psql"``).
    * @return Sink type name.
    */
   std::string name() const override { return "psql"; }

  private:
#if defined(EZSNMP_DL_HAVE_LIBPQ) && EZSNMP_DL_HAVE_LIBPQ
   std::string conninfo_;
   int batch_size_ = 100;
   int reconnect_delay_ms_ = 2000;
   bool enable_timescaledb_ = false;
   pg_conn* conn_ = nullptr;

   std::unordered_map<std::string, int64_t> series_cache_;

   struct PendingSample {
      int64_t ts_unix_ns;
      int64_t series_id;
      std::string oid_index;
      std::string snmp_type;
      std::string raw_value;
      int status;
      TypeTag type_tag;
      int64_t i64;
      double f64;
      std::string str_val;
   };
   std::vector<PendingSample> pending_;
#endif

   bool connect_db();
   void ensure_connected();
   void exec_ddl(char const* sql);
   void prepare_statements();
   void flush_pending();

   int64_t upsert_series(std::string const& dut_name,
                         std::string const& dut_ip,
                         std::string const& metric_name,
                         std::string const& oid);
};

} // namespace ezsnmp_data_logger

#endif // SWIG
