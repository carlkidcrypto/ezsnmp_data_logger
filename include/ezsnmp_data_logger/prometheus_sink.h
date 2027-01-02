#pragma once

#ifndef SWIG

#include <atomic>
#include <cstdint>
#include <map>
#include <mutex>
#include <string>
#include <thread>

#include "ezsnmp_data_logger/config.h"
#include "ezsnmp_data_logger/sink.h"

namespace ezsnmp_data_logger {

/**
 * @brief Embedded HTTP Prometheus exposition format (/metrics) sink.
 *
 * Exposes the latest numeric SNMP readings as Prometheus gauges labeled by
 * dut_name, dut_ip, metric_name, and oid, plus operational scrape counters.
 */
class PrometheusSink : public ISink {
  public:
   /**
    * @brief Construct the Prometheus sink and start the embedded HTTP exposition server.
    * @param cfg Sink configuration supplying ``prometheus_host``, ``prometheus_port``,
    *            and ``prometheus_prefix``.
    * @throws SinkError If socket creation, binding, or listening fails.
    */
   explicit PrometheusSink(SinkConfig const& cfg);

   /**
    * @brief Stop the embedded HTTP server thread and close the listening socket.
    */
   ~PrometheusSink() override;

   /**
    * @brief Update cached numeric SNMP gauge values from a polled batch for subsequent scrapes.
    * @param batch Timestamped batch of SNMP samples to expose.
    */
   void write(Batch const& batch) override;

   /**
    * @brief No-op flush hook (metrics are served directly from in-memory state on scrape).
    */
   void flush() override;

   /**
    * @brief Stop the HTTP server loop, join the background thread, and close the listening socket.
    */
   void close() override;

   /**
    * @brief Return the sink type identifier (``"prometheus"``).
    * @return Sink type name.
    */
   std::string name() const override { return "prometheus"; }

   /**
    * @brief Return the actual bound TCP port (useful when configured port is 0).
    * @return Bound TCP port number.
    */
   int bound_port() const noexcept { return bound_port_; }

   /**
    * @brief Render current Prometheus text exposition payload.
    * @return Prometheus text-format payload.
    */
   std::string render_metrics() const;

  private:
   std::string host_;
   int configured_port_ = 9761;
   int bound_port_ = 0;
   std::string prefix_ = "ezsnmp";

   intptr_t listen_fd_ = -1;
   std::atomic<bool> running_{false};
   std::thread server_thread_;

   struct MetricEntry {
      std::string dut_name;
      std::string dut_ip;
      std::string metric_name;
      std::string oid;
      double value = 0.0;
      int status = 0;
      int64_t ts_unix_ns = 0;
   };

   mutable std::mutex metrics_mutex_;
   std::map<std::string, MetricEntry> latest_metrics_;
   int64_t batches_exported_ = 0;

   void start_server();
   void serve_loop();
};

} // namespace ezsnmp_data_logger

#endif // SWIG
