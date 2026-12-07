# Evaluation and Artifact Audit

Apply every section. For each check, record: pass, fail (with location and what was observed), or not applicable (with the reason). A reviewer needs only one unanswered question from this list to recommend rejection, so report all failures, then rank them in the report.

## Contents

1. Questions and claims
2. Scale and hardware
3. Baselines
4. Confounds and attribution
5. Workloads and data
6. Methodology and statistics
7. System completeness
8. Honesty of reporting
9. Tracing numbers to their source (needs code)

## 1. Questions and claims

- Each experiment states the question it answers, and each contribution claim has at least one experiment.
- Every number in the abstract, introduction and conclusion appears in the evaluation with the same value and the same conditions.
- Recompute claimed ratios, speedups and percentage reductions directly from the paper's own tables and figures; arithmetic discrepancies are findings.
- Claimed ranges ("5x to 11x") state what varies across the range.
- No claim rests on a single configuration.

## 2. Scale and hardware

- Data size is stated in bytes and records, and is large relative to memory when the claim concerns I/O, caching or compaction. A dataset that fits in the page cache cannot support a disk-bound claim.
- Runs last long enough to reach steady state (background work such as compaction, garbage collection or checkpointing has happened during the measured interval).
- Hardware is stated in full and is server-class when the claim is about production systems. Laptop results are acceptable only for micro-benchmarks and must be labelled.
- Concurrency: multi-threaded results exist when the system would be deployed multi-threaded, with scalability shown.
- Storage: device type stated; cold and warm cache reported separately; sync or fsync policy stated.

## 3. Baselines

- The closest prior systems from the novelty step are compared, or the paper says why not.
- At least one baseline is a real, widely used system, not only the authors' reimplementation.
- Baselines are tuned with care and their configuration is recorded (versions, cache sizes, threads, compression codec and level, indexes).
- Resource budgets are equal: memory, threads, compression. A compressed system against an uncompressed one, or a single thread against a query engine's fixed startup cost, is not a comparison.
- The comparison is at the same level: a library call is not compared with a client-server query; a micro-benchmark is not compared with an end-to-end run.
- Dataset sizes, block sizes and query sets are identical across the systems within a table.

## 4. Confounds and attribution

- When the system combines several techniques, an ablation separates them. The question to ask of every headline number: which single change produced it?
- A technique the baseline could adopt too (blind writes, a Bloom filter, a cache, batching) is given to the baseline in one configuration, so the result isolates the paper's contribution.
- The result is not produced by one favourable operating point (one cache size, one skew, one selectivity). A sweep shows where the advantage starts and ends, including the crossover.
- Favourable defaults are checked: key order that clusters hot items, a single update type that always takes the fast path, a query that matches the tuned layout.

## 5. Workloads and data

- Standard benchmarks are used as specified (for YCSB: the scrambled Zipfian, the standard mixes) or the deviations are stated.
- Real datasets are named with source, date and size; synthetic data is described well enough to regenerate.
- Workloads include the cases where the technique should not help, and the paper reports them.
- The fast path's hit rate under realistic mixes is measured, not assumed, when the technique has eligibility conditions.

## 6. Methodology and statistics

- Repetitions are stated; variance, error bars or min and max are shown.
- Warm-up is stated and excluded.
- Latency is reported as percentiles, with the measurement method (open or closed loop) stated.
- Throughput is reported over time when background work can cause stalls.
- Units, axes and scales are clear; log scales are labelled; bar charts start at zero.

## 7. System completeness

A storage or data-system paper is expected to say what happens for each of these, even if the answer is "not supported":

- Inserts, updates, deletes and range operations.
- Concurrency control and isolation.
- Crash recovery and durability.
- Schema or workload change over time.
- Space reclamation and long-run behaviour.
- Integration cost with an existing engine (lines changed, interfaces needed).

## 8. Honesty of reporting

- Losses and regressions appear in the paper, not only in the repository.
- Bold face, colour and captions do not present a loss as a win.
- Limitations are in their own section and are specific.
- Words such as "production", "real", "comprehensive" and "honest" are backed by what was actually run.

## 9. Tracing numbers to their source (needs code)

Do this for the headline numbers first, then as many others as time allows.

1. **Find the producer.** For each number, find the test, script or benchmark that prints it. A number with no producer is a finding.
2. **Read what the producer measures.** Check, in the code:
   - Is the "system" a real engine or a simulation (in-memory maps and slices standing in for a store, a fixed set of files with no background work)?
   - Does the measured interval include the costs the paper says it includes (compaction, logging, sync)?
   - How are keys and operations generated? Is the distribution what the paper names?
   - What exactly does each baseline do, and is it given the same budget?
   - How is memory charged to each system's cache?
   - How long does the run take, and how many operations is it?
3. **Check the path from output to paper.** Are figures and tables generated from run output, or are values typed into a plotting script or the LaTeX by hand?
4. **Check for silent gaps.** Tests that skip when data is missing; inputs that fail to parse and are dropped without a count; errors swallowed in the measured loop.
5. **Reproduce cheaply.** Inspect scripts before running, bound execution time, and do not install system packages or download large datasets without asking. Run the suite if it is short. Compare ratios, not absolute values, when the hardware differs. Record which claims match, which differ, and which reverse direction.
6. **Check data provenance.** Are datasets fetched by a script with source, date and checksum, or read from an unrecorded local path?
7. **Check correctness evidence.** How many tests cover the core mechanism; are there property or fuzz tests; do stated theorems have preconditions that the code enforces?
8. **Compare the three descriptions.** The paper, the specification or README, and the code. Where they disagree, the code is what was measured; report each disagreement.
