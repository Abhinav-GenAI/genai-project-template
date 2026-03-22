#!/usr/bin/env python3
"""Batch evaluation script."""

def batch_eval():
    models = ["gpt-4", "claude-3", "llama-2"]
    for model in models:
        print(f"Evaluating {model}...")

if __name__ == "__main__":
    batch_eval()
