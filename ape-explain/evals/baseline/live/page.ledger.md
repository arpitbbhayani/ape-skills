# Ledger: Bloom filter false positive rate

Sources opened (fetched text saved in `src/`):
- W = Wikipedia, "Bloom filter" (wikitext, `src/wiki.txt`)
- R = RocksDB wiki, "RocksDB Bloom Filter" (`src/rocksdb.txt`)
- C = Apache Cassandra documentation, "Bloom Filters" (`src/cassandra.txt`)

## Claims

| claim | value | where it comes from | status |
|---|---|---|---|
| Bloom filter conceived by Burton Howard Bloom | 1970 | W, lead paragraph | verified |
| bits per element needed for a 1% false positive probability, any set size | fewer than 10 bits, 1% | W, lead ("fewer than 10 bits per element are required for a 1% false positive probability") | verified |
| false positive formula (1 - e^(-kn/m))^k | formula | W, "Probability of false positives" | verified |
| best number of hash functions k = (m/n) ln 2 | ln 2 = 0.69 | W, "Optimal number of hash functions"; 0.69 is ln 2 rounded | derived |
| about half the bits are set when k and m are chosen well | half | W, "Space and time advantages" | verified |
| classic Bloom filter space per key | 1.44 log2(1/e) | W, "Alternatives" | verified |
| Goel and Gupta bound: formula holds at a penalty of half an extra element and one less bit | 0.5 element, 1 bit | W, "Optimal number of hash functions" | stated, unverified |
| formula rate at 10 bits per key for k = 1, 2, 6, 7, 16 | 9.5%, 3.3%, 0.84%, 0.82%, 2.7% | derived: (1 - e^(-k/10))^k | derived |
| fill fraction at 10 bits per key for k = 1, 2, 7, 16 | 9.5%, 18%, 50.3% (50%), 80% | derived: 1 - e^(-k/10); 0.503^7 = 0.0082 | derived |
| formula rate at 5 bits per key, k = 3, and its fill | 9.2%, 45% | derived | derived |
| best whole k and formula rate at 4, 6, 8, 10, 12, 16, 20 bits per key | k = 3, 4, 6, 7, 8, 11, 14; 15%, 5.6%, 2.2%, 0.82%, 0.31%, 0.046%, 0.0067% | derived: minimum of the formula over whole k | derived |
| factor per extra bit per key at the best k | 0.62, a 38% cut | derived: 0.5^(ln 2) = 0.6185 | derived |
| bits per key for each 10x drop at the best k | 4.8 | W, 'Space and time advantages' ("adding only about 4.8 bits per element"); recomputed ln 10 / (ln 2)^2 = 4.79 | verified |
| classic formula bits per key for 50%, 25%, 10%, 1%, 0.1% | 1.44, 2.89, 4.79, 9.59, 14.38 | derived: -ln(rate) / (ln 2)^2, unrounded coefficient (cold read caught the rounded 1.44 version) | derived |
| "roughly 1 in N" column of the bits-per-key table | 1 in 7, 18, 46, 120, 320, 2,200, 15,000 | derived: 1 / formula rate, rounded to two digits | derived |
| absolute gain from 4 to 6 bits and from 16 to 20 bits | about 9 in 100; fewer than 1 in 1,000 | derived: 14.7% - 5.6% = 9.1%; 0.046% - 0.0067% = 0.039% | derived |
| check-yourself case: 5 bits per key with 7 hash functions | fill 75%, rate 14% | derived: 1 - e^(-1.4) = 0.753; 0.753^7 = 0.138 | derived |
| worked example exponent | e^(-0.7) | derived: k / b = 7 / 10 | derived |
| size of a filter for one million keys at 10 bits per key | 1.25 MB | derived: 10,000,000 bits / 8 = 1,250,000 bytes | derived |
| RocksDB effectiveness framing | 9.9 bits is 99% as effective as 100 bits per key; 15.5 bits is 99.9% | R, "Configuration basics" | stated, unverified |
| RocksDB original full filter floor and new format | about 0.1% even at 100 bits/key; below 0.1% with 16 bits per key; format_version 5, version 6.6 | R, "Full Filters (new format)" | stated, unverified |
| RocksDB sizing advice | compare NewBloomFilterPolicy(3) with no filter rather than 10 | R, "Configuration basics" | verified |
| RocksDB example setting | NewBloomFilterPolicy(10), about 10 bits per key | R, "Configuration basics" | verified |
| RocksDB bits per key range | 1 to 20 or more | R, "Configuration basics" | verified |
| RocksDB diminishing returns list | 1.5 bits 50%, 2.9 bits 25%, 4.9 bits 10%, 9.9 bits 1%, 15.5 bits 0.1%; compared with 100 bits per key | R, "Configuration basics" | stated, unverified |
| RocksDB cache-local filter vs standard at 10 bits per key, k = 6, 512-bit shards | 0.95% vs 0.84%, factor 1.13, 512 bits | R, "The math" | stated, unverified (0.84 recomputed and matches) |
| Cassandra default bloom_filter_fp_chance | 0.1 for LeveledCompactionStrategy, 0.01 otherwise | C | verified |
| Cassandra typical range | 0.01 (1%) to 0.1 (10%) | C | verified |
| Cassandra memory statement | 0.01 needs about three times the memory of 0.1 | C | stated, unverified (sizing formula gives 9.59 / 4.79 = 2.0 times) |
| stepper example size | 16 bits, 3 hash functions, 2 keys | invented for the picture; positions are illustrative | assumption |
| live run size | 2,000 keys, 20,000 lookups, first 120 bits drawn, first 60 bits in snapshots | this page's model | assumption |
| live run results at 10 bits per key, k = 1 | 9.5% of bits set, measured 9.6% | derived: model.py seeded run | derived |
| live run results at 10 bits per key, k = 7 | 51% of bits set (10,100 of 20,000 is 50.5%, shown rounded half up), measured 0.77% | derived: model.py seeded run | derived |
| live run results at 10 bits per key, k = 16 | 80% of bits set, measured 2.9% | derived: model.py seeded run | derived |
| live run results at 5 bits per key, k = 3 | 45% of bits set, measured 9.2% | derived: model.py seeded run | derived |
| slider ranges | bits per key 2 to 20, hash functions 1 to 16 | this page's choice | assumption |
| Bloom's 1970 hyphenation example | 500,000 words, 18%, 87% | W, lead | dropped |
| Bloom filters use more space than optimal | 44% | W, "Alternatives" | dropped |
| Ribbon filter savings | 30% | R | dropped |
| fill fraction at 10 bits per key and 7 hash functions, unrounded | 0.503 | derived: 1 - e^(-7/10) | derived |
| bit-position and hash-count labels on figure axes (scale marks, kept as a row because the example predates data-nocheck) | 11, 12, 13, 14, 15, 16 | figure axes | derived |

## Terms a newcomer will not know
bit array; hash function; bits per key (m/n); k (number of hash functions, also "probes"); false positive; false negative (none); fill fraction (share of bits set); SST file / SSTable.

## Sequence
1. Filter is built: m bits for n keys (bits per key = m/n), all 0.
2. Each key is hashed k times; each hash sets one bit.
3. After all keys, a fraction 1 - e^(-k / bits per key) of the bits is 1.
4. A lookup hashes the key the same way and probes k bits. Any 0: definitely absent. All 1: maybe.
5. For an absent key, all k probes hit a 1 with probability (fill)^k. That is the false positive rate.
6. Raising k: more chances to hit a 0, but each key sets more bits. Minimum at k = bits per key x ln 2, about half the bits set.

## Decisions and reasons given
- RocksDB: 10 bits per key "works well for many workloads"; cache-local probes accepted at a factor 1.13 higher rate "for the speed boost".
- Cassandra: lower fp chance for more RAM and slower disks; higher for less RAM or fast disks.

## Assumptions (mine, not the sources')
- The reader's database is an LSM-style store such as RocksDB or Cassandra (used as the two examples).
- The live figure treats hash functions as ideal: uniform and independent (same assumption as the formula).
- The gap between RocksDB's bits-per-key list and the classic formula is read as a property of RocksDB's implementation; the wiki does not say how the list was computed.

## Unknowns
- How Cassandra turns bloom_filter_fp_chance into bits per key and a number of hash functions: not in C.
- Why Cassandra says "about three times" where the classic formula gives two times: not in C.
- How RocksDB chooses k from bits per key: not in R as fetched (only the k = 6 worked example).
- What a false positive costs in read latency: workload dependent, no source number.
