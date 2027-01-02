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
 * @brief Buffered per-DUT newline-delimited JSON (.jsonl) storage sink.
 */
class JsonlSink : public ISink {
  public:
   /**
    * @brief Initialize the JSONL sink and ensure the target output directory exists.
    * @param cfg Sink configuration supplying ``dir`` and ``flush_every_n``.
    * @throws SinkError If the output directory cannot be created.
    */
   explicit JsonlSink(SinkConfig const& cfg);

   /**
    * @brief Flush all buffered JSONL records and close open per-DUT file handles.
    */
   ~JsonlSink() override;

   /**
    * @brief Buffer compact JSONL lines for a polled batch, flushing when the threshold is reached.
    * @param batch Timestamped batch of SNMP samples to serialize.
    * @throws SinkError If the per-DUT JSONL file cannot be opened for appending.
    */
   void write(Batch const& batch) override;

   /**
    * @brief Write all buffered JSONL lines to disk and flush every open file stream.
    */
   void flush() override;

   /**
    * @brief Flush pending lines and close all open per-DUT JSONL file streams without throwing.
    */
   void close() noexcept override;

   /**
    * @brief Return the sink type identifier (``"jsonl"``).
    * @return Sink type name.
    */
   std::string name() const override { return "jsonl"; }

  private:
   std::string dir_;
   size_t flush_every_n_ = 64;

   using FileState = BufferedFileState;
   std::unordered_map<std::string, FileState> files_;
   FileState& get_or_open(std::string const& dut_name);
};

} // namespace ezsnmp_data_logger

#endif // SWIG
