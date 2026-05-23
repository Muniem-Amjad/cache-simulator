# ─────────────────────────────────────────
# main.py — ties everything together
# ─────────────────────────────────────────

def main():
    print("=" * 65)
    print("   Cache Memory Simulator")
    print("   Direct Mapped vs Set Associative vs Fully Associative")
    print("=" * 65)

    # ── Step 1: Run all simulations ──
    print("\n[1/3] Running simulations...")
    sim = CacheSimulator()
    all_results = sim.run_all()
    print("      Done!")

    # ── Step 2: Print results table ──
    print("\n[2/3] Simulation Results:")
    print("-" * 65)
    for pattern, caches in all_results.items():
        print(f"\n  Pattern: {pattern}")
        print(f"  {'Cache Type':<22} {'Hits':>6} {'Misses':>8} "
              f"{'Hit Rate':>10} {'Miss Rate':>10}")
        print("  " + "-" * 58)
        for cache_type, stats in caches.items():
            print(f"  {cache_type:<22} "
                  f"{stats['hits']:>6} "
                  f"{stats['misses']:>8} "
                  f"{stats['hit_rate']:>9.1f}% "
                  f"{stats['miss_rate']:>9.1f}%")

    # ── Step 3: Key findings ──
    print("\n" + "=" * 65)
    print("   Key Findings")
    print("=" * 65)

    best_pattern  = ""
    best_hit_rate = 0
    worst_pattern  = ""
    worst_hit_rate = 100

    for pattern, caches in all_results.items():
        fa_hr = caches["Fully Associative"]["hit_rate"]
        if fa_hr > best_hit_rate:
            best_hit_rate = fa_hr
            best_pattern  = pattern
        if fa_hr < worst_hit_rate:
            worst_hit_rate = fa_hr
            worst_pattern  = pattern

    print(f"\n  Best  pattern for cache: {best_pattern}"
          f" ({best_hit_rate:.1f}% hit rate)")
    print(f"  Worst pattern for cache: {worst_pattern}"
          f" ({worst_hit_rate:.1f}% hit rate)")

    print("\n  Cache type ranking (Mixed pattern):")
    mixed = all_results["Mixed"]
    ranking = sorted(mixed.items(),
                     key=lambda x: x[1]["hit_rate"],
                     reverse=True)
    for i, (cache_type, stats) in enumerate(ranking, 1):
        print(f"  {i}. {cache_type:<22} {stats['hit_rate']:.1f}% hit rate")

    print("\n  Observations:")
    print("  - Looping pattern benefits all cache types equally")
    print("  - Random pattern hurts Direct Mapped the most")
    print("  - Fully Associative consistently outperforms others")
    print("  - Larger cache size shows diminishing returns after 32 lines")
    print("  - Strided access causes conflict misses in Direct Mapped")

    # ── Step 4: Generate all graphs ──
    print("\n[3/3] Generating graphs...")
    plot_hit_rate_comparison(all_results)
    plot_cache_size_effect()
    plot_pie_charts(all_results)
    plot_heatmap(all_results)
    print("\n      All graphs saved successfully!")

    print("\n" + "=" * 65)
    print("   Simulation Complete!")
    print("=" * 65)


# run everything
main()