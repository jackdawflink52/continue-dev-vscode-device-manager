# Continue.dev VSCode (v3.0.7) — Portable CUDA / FP8 Inference Launcher (build fe647b6f)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "Continue.dev VSCode",
    "version": "v3.0.7",
    "build_id": "fe647b6f",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7874,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
