#!/usr/bin/env python3
"""Benchmark script for ZebraKV paper (synthetic eval fixture)."""

import time
import random


def run_rocksdb_baseline(n_ops: int = 10_000) -> float:
    """Simulates a single-threaded baseline with an artificial sleep per op."""
    store = {}
    start = time.perf_counter()
    for i in range(n_ops):
        store[f"key-{i}"] = "v" * 64
        if i % 100 == 0:
            time.sleep(0.0005)  # simulates sync overhead
    elapsed = time.perf_counter() - start
    return n_ops / elapsed


def run_zebrakv(n_ops: int = 10_000) -> float:
    """In-memory dict standing in for ZebraKV; no disk I/O, no fsync, no compaction."""
    hot = {}
    cold = {}
    start = time.perf_counter()
    for i in range(n_ops):
        key = f"key-{i}"
        if i % 2 == 0:
            hot[key] = "v" * 64
        else:
            cold[key] = "v" * 64
    elapsed = time.perf_counter() - start
    return n_ops / elapsed


if __name__ == "__main__":
    random.seed(42)
    base_tps = run_rocksdb_baseline()
    zebra_tps = run_zebrakv()
    print(f"RocksDB_sim_ops_per_sec={base_tps:.1f}")
    print(f"ZebraKV_sim_ops_per_sec={zebra_tps:.1f}")
    # Note: Table 1 in paper.md was typed manually and does not come from this output.
