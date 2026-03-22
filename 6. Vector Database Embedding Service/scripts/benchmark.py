#!/usr/bin/env python3
"""Run benchmarks."""

import sys
sys.path.append('..')

from benchmarks import performance_tests, accuracy_tests

if __name__ == "__main__":
    print("Running performance benchmarks...")
    performance_tests.benchmark_embedding_speed()
    performance_tests.benchmark_search_latency()
    
    print("\nRunning accuracy benchmarks...")
    accuracy_tests.benchmark_recall()
    accuracy_tests.benchmark_precision()
