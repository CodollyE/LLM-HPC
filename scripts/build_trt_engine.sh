#!/usr/bin/env bash
# Usage: bash scripts/build_trt_engine.sh model.onnx
# Requires trtexec in PATH (TensorRT)
set -e
ONNX="$1"
if [ -z "$ONNX" ]; then
  echo "Usage: $0 model.onnx"
  exit 1
fi

NAME="${ONNX%.*}"
echo "Building FP32 engine..."
trtexec --onnx="$ONNX" --saveEngine="${NAME}_fp32.trt" --workspace=4096
echo "Building FP16 engine..."
trtexec --onnx="$ONNX" --saveEngine="${NAME}_fp16.trt" --workspace=4096 --fp16
echo "Done. Engines: ${NAME}_fp32.trt ${NAME}_fp16.trt"