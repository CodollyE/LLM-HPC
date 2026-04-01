#pragma once
#include <chrono>

struct ScopedTimer {
    const char* name;
    std::chrono::high_resolution_clock::time_point start;
    ScopedTimer(const char* n);
    ~ScopedTimer();
};