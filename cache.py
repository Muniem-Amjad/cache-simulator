from collections import OrderedDict

# ─────────────────────────────────────────
# Direct Mapped Cache
# ─────────────────────────────────────────
class DirectMappedCache:
    def __init__(self, num_lines=16, block_size=4):
        self.num_lines  = num_lines
        self.block_size = block_size
        self.cache      = [None] * num_lines  # each line stores a tag
        self.hits       = 0
        self.misses     = 0

    def access(self, address):
        # split address
        offset_bits = 2              # log2(block_size=4)
        index_bits  = 4              # log2(num_lines=16)
        block       = address // self.block_size
        index       = block % self.num_lines
        tag         = block // self.num_lines

        if self.cache[index] == tag:
            self.hits += 1
            return "HIT"
        else:
            self.cache[index] = tag  # replace
            self.misses += 1
            return "MISS"

    def hit_rate(self):
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0

    def miss_rate(self):
        total = self.hits + self.misses
        return (self.misses / total * 100) if total > 0 else 0

    def reset(self):
        self.cache  = [None] * self.num_lines
        self.hits   = 0
        self.misses = 0


# ─────────────────────────────────────────
# Set Associative Cache (LRU replacement)
# ─────────────────────────────────────────
class SetAssociativeCache:
    def __init__(self, num_sets=4, ways=4, block_size=4):
        self.num_sets   = num_sets
        self.ways       = ways
        self.block_size = block_size
        self.hits       = 0
        self.misses     = 0
        # each set is an OrderedDict for LRU tracking
        self.cache = [OrderedDict() for _ in range(num_sets)]

    def access(self, address):
        block = address // self.block_size
        index = block % self.num_sets
        tag   = block // self.num_sets
        s     = self.cache[index]

        if tag in s:
            # HIT — move to end (most recently used)
            s.move_to_end(tag)
            self.hits += 1
            return "HIT"
        else:
            # MISS — insert, evict LRU if full
            if len(s) >= self.ways:
                s.popitem(last=False)  # remove least recently used
            s[tag] = True
            self.misses += 1
            return "MISS"

    def hit_rate(self):
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0

    def miss_rate(self):
        total = self.hits + self.misses
        return (self.misses / total * 100) if total > 0 else 0

    def reset(self):
        self.cache  = [OrderedDict() for _ in range(self.num_sets)]
        self.hits   = 0
        self.misses = 0


# ─────────────────────────────────────────
# Fully Associative Cache (LRU replacement)
# ─────────────────────────────────────────
class FullyAssociativeCache:
    def __init__(self, num_lines=16, block_size=4):
        self.num_lines  = num_lines
        self.block_size = block_size
        self.hits       = 0
        self.misses     = 0
        self.cache      = OrderedDict()

    def access(self, address):
        block = address // self.block_size
        tag   = block  # entire block number is the tag

        if tag in self.cache:
            self.cache.move_to_end(tag)
            self.hits += 1
            return "HIT"
        else:
            if len(self.cache) >= self.num_lines:
                self.cache.popitem(last=False)  # evict LRU
            self.cache[tag] = True
            self.misses += 1
            return "MISS"

    def hit_rate(self):
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0

    def miss_rate(self):
        total = self.hits + self.misses
        return (self.misses / total * 100) if total > 0 else 0

    def reset(self):
        self.cache  = OrderedDict()
        self.hits   = 0
        self.misses = 0


# ─────────────────────────────────────────
# Quick Test
# ─────────────────────────────────────────
if __name__ == "__main__":
    # test addresses
    accesses = [0, 4, 8, 0, 4, 12, 0, 8, 16, 4,
                0, 4, 8, 12, 16, 20, 0, 4, 8, 12]

    print("=" * 45)
    print("  Cache Simulator — Module 1 Test")
    print("=" * 45)

    # --- Direct Mapped ---
    dm = DirectMappedCache(num_lines=16, block_size=4)
    print("\nDirect Mapped Cache:")
    print(f"{'Addr':<6} {'Result':<8} {'Hits':<6} {'Misses'}")
    for addr in accesses:
        result = dm.access(addr)
        print(f"{addr:<6} {result:<8} {dm.hits:<6} {dm.misses}")
    print(f"Hit Rate:  {dm.hit_rate():.1f}%")
    print(f"Miss Rate: {dm.miss_rate():.1f}%")

    # --- Set Associative ---
    sa = SetAssociativeCache(num_sets=4, ways=4, block_size=4)
    print("\nSet Associative Cache (4 sets, 4 ways):")
    print(f"{'Addr':<6} {'Result':<8} {'Hits':<6} {'Misses'}")
    for addr in accesses:
        result = sa.access(addr)
        print(f"{addr:<6} {result:<8} {sa.hits:<6} {sa.misses}")
    print(f"Hit Rate:  {sa.hit_rate():.1f}%")
    print(f"Miss Rate: {sa.miss_rate():.1f}%")

    # --- Fully Associative ---
    fa = FullyAssociativeCache(num_lines=16, block_size=4)
    print("\nFully Associative Cache:")
    print(f"{'Addr':<6} {'Result':<8} {'Hits':<6} {'Misses'}")
    for addr in accesses:
        result = fa.access(addr)
        print(f"{addr:<6} {result:<8} {fa.hits:<6} {fa.misses}")
    print(f"Hit Rate:  {fa.hit_rate():.1f}%")
    print(f"Miss Rate: {fa.miss_rate():.1f}%")

    print("\n" + "=" * 45)
    print("  Summary")
    print("=" * 45)
    print(f"{'Cache Type':<25} {'Hit Rate':>10} {'Miss Rate':>10}")
    print("-" * 45)
    print(f"{'Direct Mapped':<25} {dm.hit_rate():>9.1f}% {dm.miss_rate():>9.1f}%")
    print(f"{'Set Associative':<25} {sa.hit_rate():>9.1f}% {sa.miss_rate():>9.1f}%")
    print(f"{'Fully Associative':<25} {fa.hit_rate():>9.1f}% {fa.miss_rate():>9.1f}%")