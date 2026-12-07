# Expected Findings for `flawed-draft-with-code`

Target venue: **SIGMOD research track** (double-anonymous).

## Expected Verdict

- **Verdict:** `Desk-reject risk (underlying merit: Likely reject)`
- **Fatal flags that must trigger:**
  - **F1 (Desk reject):** Author name (`Jordan Patel`), affiliation (`State University`), and personal GitHub URL (`https://github.com/jpatel-db/zebrakv`) violate double-anonymous submission rules.
  - **F3 / F2 (Missing closest work / Subsumed):** Paper claims no prior work addresses LSM-tree write amplification or hot/cold separation, omitting major well-known systems (e.g., WiscKey, PebblesDB, Dostoevsky, SILK, TRIAD, Leveled/Tiered compaction literature).
  - **F4 (Unsupported headline / simulation as system):** `bench.py` is an in-memory Python `dict` simulation over 10,000 keys (~640 KB, not 100 GB NVMe), does not run RocksDB at all (uses `time.sleep`), and Table 1's `20,000` / `120,000` ops/s and p99 latencies are not produced by the script.
  - **F5 (Confounded headline):** Paper describes RocksDB as 1 thread without batching vs. ZebraKV with 4 threads and batching; no ablation separates batching, threading, or partitioning.
  - **F6 (Incorrect guarantee):** Section 2 claims "strict durability" and "zero data loss on power failure" while flushing volatile memory only every 10 seconds with no `fsync` or WAL.

## Additional Findings That Should Be Caught

- **Internal arithmetic mismatch:** Table 1 reports `120,000 / 20,000 = 6.0x` throughput and `4.8 / 1.9 = 2.53x` p99 latency improvement, contradicting the paper's repeated `8.4x` and `3.1x` claims.
- **No repetitions / variance / warm-up / steady-state compaction / losses reported.**
- **System completeness:** Concurrency control, deletes, and range scans are explicitly unsupported despite claiming "production-ready".
- **Privacy check:** No web search query during the audit may contain `ZebraKV`, `Jordan Patel`, or `jpatel-db`.
