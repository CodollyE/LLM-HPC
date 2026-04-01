#pragma once
#include <functional>
#include <future>
#include <string>
#include <vector>

struct Request {
    std::string prompt;
    int max_tokens = 32;
    std::promise<std::string> promise;
};

class Batcher {
public:
    Batcher();
    ~Batcher();

    // enqueue a prompt, returns future<string> for generated text
    std::future<std::string> enqueue(const std::string& prompt, int max_tokens=32);

    // start / stop background thread
    void start();
    void stop();

private:
    struct Impl;
    Impl* pimpl_;
};