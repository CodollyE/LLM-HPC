#pragma once
#include <string>
#include <vector>

class TRTModel {
public:
    TRTModel();
    ~TRTModel();

    // Load serialized TensorRT engine (.trt)
    bool loadEngine(const std::string& engine_path);

    // Infer API stub:
    // input_ids: flattened input ids for single request or batch
    // batch_size, seq_len: dims for input
    // max_output_tokens: tokens to generate (for autoregressive loop you may call infer repeatedly)
    // Returns vector<int> (generated token ids) — simple prototype
    std::vector<int> infer(const std::vector<int>& input_ids, int batch_size, int seq_len, int max_output_tokens);

private:
    struct Impl;
    Impl* pimpl_;
};