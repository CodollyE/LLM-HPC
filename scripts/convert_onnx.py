#!/usr/bin/env python3
"""
Minimal HuggingFace -> ONNX exporter for causal LM.
Note: Some models require special export handling. This script is for simple models (gpt2/opt small).
Usage:
  python scripts/convert_onnx.py --model facebook/opt-125m --output model.onnx
"""
import argparse
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

def export(model_name, output, opset=13):
    tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
    model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float32)
    model.eval()
    sample = tokenizer("Hello world", return_tensors="pt")
    input_ids = sample["input_ids"]
    # Some models expect additional args; adjust if needed
    with torch.no_grad():
        torch.onnx.export(
            model,
            (input_ids,),
            output,
            input_names=["input_ids"],
            output_names=["logits"],
            dynamic_axes={
                "input_ids": {0: "batch", 1: "seq"},
                "logits": {0: "batch", 1: "seq"}
            },
            opset_version=opset,
            do_constant_folding=True,
            verbose=False
        )
    print("Exported ONNX to", output)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--opset", type=int, default=13)
    args = p.parse_args()
    export(args.model, args.output, args.opset)