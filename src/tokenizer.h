#pragma once
#include <string>
#include <vector>

class Tokenizer {
public:
    Tokenizer(const std::string& model_path="");
    ~Tokenizer();

    // Encode text to token ids
    std::vector<int> encode(const std::string& text);

    // Decode token ids to text
    std::string decode(const std::vector<int>& ids);

private:
    struct Impl;
    Impl* pimpl_;
};