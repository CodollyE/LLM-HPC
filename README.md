# vllm-cpp-skeleton

Minimal C++ skeleton for LLM inference using TensorRT.
This repository provides a small end-to-end scaffold:
- Export HF model -> ONNX (Python)
- Build TensorRT engine (trtexec)
- C++ server skeleton (TensorRT engine loader, tokenizer wrapper, simple batcher)
- Bench client (Python) for latency / throughput tests

This is a starting point: core parts (trt infer, batching, HTTP glue) are skeletons with clear TODOs so you can implement optimizations incrementally.

## Quickstart (high level)

Prerequisites
- NVIDIA GPU, drivers, CUDA toolkit
- TensorRT runtime + dev (trtexec available)
- CMake >= 3.18, a C++17 compiler
- Python 3.8+ for helper scripts

1. Create a python venv and install helper deps:
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt

2. Export a small model to ONNX (example: facebook/opt-125m)
   python scripts/convert_onnx.py --model facebook/opt-125m --output model.onnx

3. Build TensorRT engine (FP16)
   bash scripts/build_trt_engine.sh model.onnx

   This will generate model_fp32.trt and model_fp16.trt if trtexec succeeds.

4. Build C++ server
   mkdir build && cd build
   cmake .. -DTENSORRT_ROOT=/path/to/TensorRT
   make -j

5. Run server (example)
   ./server --engine ../model_fp16.trt --port 8080

6. Run bench (from repo root)
   source .venv/bin/activate
   python bench/bench_client.py --url http://localhost:8080/generate --concurrency 4 --total 40

## What to implement next (recommended order)
1. Implement `trt_engine.cpp::infer()` — load engine, create execution context, implement enqueue (IExecutionContext::enqueueV2) and manage CUDA buffers.
2. Hook up tokenizer to real sentencepiece / hf-tokenizers (C++ API).
3. Implement `Batcher` to aggregate requests (max_batch + max_wait_ms).
4. Add async memcpy + CUDA streams to overlap host<->device copies and kernel execution.
5. Produce FP16/INT8 engines and measure quality-vs-speed.
6. Profile with `nsys` / Nsight and document improvements.

## Resume bullet example
- "Implemented an end-to-end LLM inference service in C++ (TensorRT) with asynchronous batch scheduling and FP16 engine, achieving X× throughput improvement vs baseline; includes tokenizer integration, bench scripts and profiling artifacts."

See also comments in source files for TODOs and guidance.