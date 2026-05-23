import random

# ─────────────────────────────────────────
# Access Pattern Generator
# ─────────────────────────────────────────
class PatternGenerator:

    @staticmethod
    def sequential(num_accesses=100, max_addr=256):
        # access memory in order 0,1,2,3...
        return [i % max_addr for i in range(num_accesses)]

    @staticmethod
    def random_pattern(num_accesses=100, max_addr=256, seed=42):
        # completely random addresses
        random.seed(seed)
        return [random.randint(0, max_addr-1) for _ in range(num_accesses)]

    @staticmethod
    def looping(num_accesses=100, loop_size=32):
        # repeatedly access same small region
        # simulates a tight loop in code
        return [(i % loop_size) for i in range(num_accesses)]

    @staticmethod
    def strided(num_accesses=100, stride=8, max_addr=256):
        # access every N bytes — common in array/matrix ops
        return [(i * stride) % max_addr for i in range(num_accesses)]

    @staticmethod
    def mixed(num_accesses=100, max_addr=256, seed=42):
        # mix of all patterns — closest to real programs
        random.seed(seed)
        pattern = []
        for i in range(num_accesses):
            r = random.random()
            if r < 0.4:
                # sequential chunk
                pattern.append(i % max_addr)
            elif r < 0.7:
                # loop
                pattern.append(i % 32)
            else:
                # random
                pattern.append(random.randint(0, max_addr-1))
        return pattern


# ─────────────────────────────────────────
# Simulator — runs all cache types on
# a given pattern and returns results
# ─────────────────────────────────────────
class CacheSimulator:

    def __init__(self):
        self.results = {}

    def run(self, pattern_name, addresses):
        dm = DirectMappedCache(num_lines=16, block_size=4)
        sa = SetAssociativeCache(num_sets=4, ways=4, block_size=4)
        fa = FullyAssociativeCache(num_lines=16, block_size=4)

        for addr in addresses:
            dm.access(addr)
            sa.access(addr)
            fa.access(addr)

        self.results[pattern_name] = {
            "Direct Mapped": {
                "hits":      dm.hits,
                "misses":    dm.misses,
                "hit_rate":  dm.hit_rate(),
                "miss_rate": dm.miss_rate()
            },
            "Set Associative": {
                "hits":      sa.hits,
                "misses":    sa.misses,
                "hit_rate":  sa.hit_rate(),
                "miss_rate": sa.miss_rate()
            },
            "Fully Associative": {
                "hits":      fa.hits,
                "misses":    fa.misses,
                "hit_rate":  fa.hit_rate(),
                "miss_rate": fa.miss_rate()
            }
        }
        return self.results[pattern_name]

    def run_all(self):
        pg = PatternGenerator()

        patterns = {
            "Sequential": pg.sequential(100, 256),
            "Random":     pg.random_pattern(100, 256),
            "Looping":    pg.looping(100, 32),
            "Strided":    pg.strided(100, 3, 256),
            "Mixed":      pg.mixed(100, 256)
        }

        for name, addresses in patterns.items():
            self.run(name, addresses)

        return self.results


# ─────────────────────────────────────────
# Run and print results
# ─────────────────────────────────────────
sim = CacheSimulator()
all_results = sim.run_all()

print("=" * 65)
print("   Cache Simulator — Module 2 Results")
print("=" * 65)

for pattern, caches in all_results.items():
    print(f"\nPattern: {pattern}")
    print(f"  {'Cache Type':<22} {'Hits':>6} {'Misses':>8} {'Hit Rate':>10} {'Miss Rate':>10}")
    print("  " + "-" * 58)
    for cache_type, stats in caches.items():
        print(f"  {cache_type:<22} "
              f"{stats['hits']:>6} "
              f"{stats['misses']:>8} "
              f"{stats['hit_rate']:>9.1f}% "
              f"{stats['miss_rate']:>9.1f}%")

print("\n" + "=" * 65)
print("   Key Observations")
print("=" * 65)

for pattern, caches in all_results.items():
    dm_hr = caches['Direct Mapped']['hit_rate']
    sa_hr = caches['Set Associative']['hit_rate']
    fa_hr = caches['Fully Associative']['hit_rate']
    best  = max(dm_hr, sa_hr, fa_hr)
    if best == fa_hr:
        winner = "Fully Associative"
    elif best == sa_hr:
        winner = "Set Associative"
    else:
        winner = "Direct Mapped"
    print(f"  {pattern:<12} → best: {winner:<22} ({best:.1f}% hit rate)")