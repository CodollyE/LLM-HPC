#include "batcher.h"
#include <iostream>

// Minimal Batcher skeleton: this implementation simply handles requests synchronously.
// Replace with a real batching loop: gather requests up to max_batch or wait max_wait_ms then call model->infer()

struct Batcher::Impl {
    bool running = false;
    // TODO: queue, mutex, condvar, pointer to model/tokenizer
};

Batcher::Batcher() {
    pimpl_ = new Impl();
}

Batcher::~Batcher() {
    delete pimpl_;
}

void Batcher::start() {
    pimpl_->running = true;
    // TODO: spawn background thread to collect/dispatch batches
}

void Batcher::stop() {
    pimpl_->running = false;
    // TODO: join thread
}

std::future<std::string> Batcher::enqueue(const std::string& prompt, int max_tokens) {
    std::promise<std::string> p;
    auto f = p.get_future();
    // For skeleton: immediately fulfill using echo
    std::string out = "ECHO: " + prompt;
    p.set_value(out);
    return f;
}