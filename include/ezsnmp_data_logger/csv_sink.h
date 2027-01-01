#pragma once

#ifndef SWIG

#include <fstream>
#include <string>
#include <unordered_map>
#include <vector>

#include "ezsnmp_data_logger/config.h"
#include "ezsnmp_data_logger/sink.h"

namespace ezsnmp_data_logger {

/**
 * @brief Buffered RFC-4180 compliant per-DUT CSV storage sink.
 */
class CsvSink : public ISink {
  public:
   /**
    * @brief Initialize the CSV sink and ensure the target output directory exists.
    * @param cfg Sink configuration supplying ``dir`` and ``flush_every_n``.
    * @throws SinkError If the output directory cannot be created.
    */
   explicit CsvSink(SinkConfig const& cfg);

   /**
    * @brief Flush all buffered CSV rows and close open per-DUT file handles.
    */
   ~CsvSink() override;

   /**
    * @brief Buffer RFC-4180 CSV rows for a polled batch, flushing when the threshold is reached.
    * @param batch Timestamped batch of SNMP samples to serialize.
    * @throws SinkError If the per-DUT CSV file cannot be opened for appending.
    */
   void write(Batch const& batch) override;

   /**
    * @brief Write all buffered rows to disk and flush every open CSV file stream.
    */
   void flush() override;

   /**
    * @brief Flush pending rows and close all open per-DUT CSV file streams without throwing.
    */
   void close() noexcept override;

   /**
    * @brief Return the sink type identifier (``"csv"``).
    * @return Sink type name.
    */
   std::string name() const override { return "csv"; }

  private:
   std::string csv_dir_;
   size_t flush_every_n_ = 64;

   using FileState = BufferedFileState;
   std::unordered_map<std::string, FileState> files_;
   FileState& get_or_open(std::string const& dut_name);
};

} // namespace ezsnmp_data_logger

#endif // SWIG
