#!/usr/bin/env bash
# Start llama-server for the local worker. Loopback only.
# Flags follow the llama.cpp release that added Qwen4 (b12969, 3 Dec 2026).
# Check them against `llama-server --help` of the installed release before first use.
set -euo pipefail
MODEL="${MODEL:-$HOME/models/Qwen4-35B-A3B-UD-Q4_K_XL.gguf}"
exec llama-server \
  --model "$MODEL" \
  --host 127.0.0.1 --port 8080 \
  --ctx-size 65536 \
  --n-gpu-layers 999 \
  --override-tensor 'per_layer_token_embd=CPU' \
  --jinja \
  --alias qwen4-35b-a3b
