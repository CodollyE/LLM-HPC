#include <iostream>
#include <string>
#include "trt_engine.h"
#include "tokenizer.h"
#include "batcher.h"

// NOTE:
// This is a skeleton showing how components fit together.
// For a real HTTP server, add a lightweight library such as cpp-httplib (single header) or use gRPC.
// See https://github.com/yhirose/cpp-httplib

int main(int argc, char** argv) {
    std::string engine_path = "model_fp16.trt";
    int port = 8080;

    // TODO: parse argv for engine path & port

    TRTModel model;
    if (!model.loadEngine(engine_path)) {
        std::cerr << "Failed to load engine: " << engine_path << std::endl;
        return 1;
    }

    Tokenizer tokenizer(""); // pass sentencepiece model path if available
    Batcher batcher;
    batcher.start();

    std::cout << "Server skeleton ready (not a real HTTP server). Implement HTTP listener using cpp-httplib or gRPC.\n";
    std::cout << "This skeleton will exit. Replace with actual server loop.\n";

    batcher.stop();
    return 0;
}