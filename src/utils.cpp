#include "utils.h"
#include <iostream>

ScopedTimer::ScopedTimer(const char* n) : name(n), start(std::chrono::high_resolution_clock::now()) {}
ScopedTimer::~ScopedTimer() {
    auto dur = std::chrono::duration_cast<std::chrono::microseconds>(std::chrono::high_resolution_clock::now() - start).count();
    std::cerr << "[TIMER] " << name << ": " << dur << " us\n";
}