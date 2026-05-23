# Cache Memory Simulator

A Python-based cache memory simulator that models and compares three cache
architectures — Direct Mapped, Set Associative, and Fully Associative — across
five real-world memory access patterns. Includes hit/miss analysis, LRU replacement
policy, and four performance visualization graphs.

---

## What is Cache Memory?

Cache is a small, fast memory that sits between the CPU and RAM. When the CPU
requests data, it first checks the cache. If found, it is a hit (fast). If not,
it is a miss (slow — must fetch from RAM).

```
CPU ──► Cache ──► RAM ──► Storage
       fastest    slow    slowest
```

---

## Cache Types Simulated

| Cache Type | Description |
|---|---|
| Direct Mapped | Each memory block maps to exactly one cache line |
| Set Associative | Each block maps to one set, any line within (4-way LRU) |
| Fully Associative | Any block can go anywhere in cache (LRU replacement) |

---

## Access Patterns Tested

| Pattern | Description |
|---|---|
| Sequential | Addresses accessed in order 0, 1, 2, 3 ... |
| Random | Completely random addresses |
| Looping | Same small region accessed repeatedly |
| Strided | Every N bytes — common in arrays and matrices |
| Mixed | Combination of all patterns — closest to real programs |

---

## Configuration

| Parameter | Value |
|---|---|
| Cache lines | 16 |
| Block size | 4 bytes |
| Address space | 256 bytes |
| Replacement policy | LRU (Least Recently Used) |
| Set Associative sets | 4 sets × 4 ways |
| Accesses per test | 100 |

---

## Simulation Results

```
Pattern: Sequential
  Cache Type             Hits   Misses   Hit Rate  Miss Rate
  Direct Mapped            75       25      75.0%      25.0%
  Set Associative          75       25      75.0%      25.0%
  Fully Associative        75       25      75.0%      25.0%

Pattern: Random
  Cache Type             Hits   Misses   Hit Rate  Miss Rate
  Direct Mapped            21       79      21.0%      79.0%
  Set Associative          28       72      28.0%      72.0%
  Fully Associative        31       69      31.0%      69.0%

Pattern: Looping
  Cache Type             Hits   Misses   Hit Rate  Miss Rate
  Direct Mapped            92        8      92.0%       8.0%
  Set Associative          92        8      92.0%       8.0%
  Fully Associative        92        8      92.0%       8.0%

Pattern: Strided
  Cache Type             Hits   Misses   Hit Rate  Miss Rate
  Direct Mapped            25       75      25.0%      75.0%
  Set Associative          25       75      25.0%      75.0%
  Fully Associative        25       75      25.0%      75.0%

Pattern: Mixed
  Cache Type             Hits   Misses   Hit Rate  Miss Rate
  Direct Mapped            48       52      48.0%      52.0%
  Set Associative          52       48      52.0%      48.0%
  Fully Associative        54       46      54.0%      46.0%
```

---

## Key Findings

```
Best  pattern for cache : Looping (92.0% hit rate)
Worst pattern for cache : Strided (25.0% hit rate)

Cache type ranking on Mixed pattern:
  1. Fully Associative    54.0%
  2. Set Associative      52.0%
  3. Direct Mapped        48.0%
```

- Looping pattern benefits all cache types equally — small working set fits entirely in cache
- Random pattern hurts Direct Mapped the most due to conflict misses
- Fully Associative consistently outperforms others thanks to flexible placement
- Larger cache size shows diminishing returns after 32 lines
- Strided access causes thrashing in Direct Mapped when stride aligns with cache size

---

## Graphs

### Graph 1 — Hit Rate Comparison Across Patterns
![Hit Rate Comparison](graph1_hit_rate_comparison.png)

### Graph 2 — Hit Rate vs Cache Size
![Cache Size Effect](graph2_cache_size_effect.png)

### Graph 3 — Hit vs Miss Distribution (Mixed Pattern)
![Pie Charts](graph3_hit_miss_pie.png)

### Graph 4 — Cache Hit Rate Heatmap
![Heatmap](graph4_heatmap.png)

---

## File Structure

```
cache-simulator/
├── cache.py        # Direct Mapped, Set Associative, Fully Associative classes
├── simulator.py    # Access pattern generator and simulation runner
├── visualizer.py   # 4 graph generation functions using matplotlib
├── main.py         # Ties everything together — run this
└── README.md       # This file
```

---

## How to Run

### On Google Colab (recommended)
1. Go to colab.google.com
2. Create a new notebook
3. Paste each file as a separate cell in order: cache.py → simulator.py → visualizer.py → main.py
4. Run all cells
5. Graphs will render inline and save as PNG files

### Locally
```bash
# Install dependencies
pip install matplotlib numpy

# Run simulator
python main.py
```

---

## Concepts Demonstrated

- Cache memory architecture and organization
- Direct mapped, set associative and fully associative cache design
- LRU (Least Recently Used) replacement policy
- Cache hit and miss rate analysis
- Memory access pattern effects on cache performance
- Conflict misses and cache thrashing
- Diminishing returns with increasing cache size
- Data visualization with matplotlib

---

## Tools Used

| Tool | Purpose |
|---|---|
| Python 3 | Core simulation logic |
| matplotlib | Graph and chart generation |
| numpy | Numerical operations for heatmap |
| Google Colab | Online Python environment |
| Git + GitHub | Version control |

---

## Author

Muniem Amjad
Computer Engineering Student
