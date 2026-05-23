import matplotlib.pyplot as plt
import numpy as np

# ─────────────────────────────────────────
# Graph 1 — Hit Rate Comparison Bar Chart
# ─────────────────────────────────────────
def plot_hit_rate_comparison(results):
    patterns     = list(results.keys())
    cache_types  = ["Direct Mapped", "Set Associative", "Fully Associative"]
    colors       = ["#e74c3c", "#3498db", "#2ecc71"]

    x     = np.arange(len(patterns))
    width = 0.25

    fig, ax = plt.subplots(figsize=(12, 6))

    for i, (cache_type, color) in enumerate(zip(cache_types, colors)):
        hit_rates = [results[p][cache_type]["hit_rate"] for p in patterns]
        bars = ax.bar(x + i * width, hit_rates, width,
                      label=cache_type, color=color, alpha=0.85)
        # add value labels on bars
        for bar, val in zip(bars, hit_rates):
            ax.text(bar.get_x() + bar.get_width()/2,
                    bar.get_height() + 0.8,
                    f"{val:.0f}%",
                    ha="center", va="bottom",
                    fontsize=8, fontweight="bold")

    ax.set_xlabel("Access Pattern", fontsize=12)
    ax.set_ylabel("Hit Rate (%)", fontsize=12)
    ax.set_title("Cache Hit Rate Comparison Across Access Patterns",
                 fontsize=14, fontweight="bold")
    ax.set_xticks(x + width)
    ax.set_xticklabels(patterns, fontsize=11)
    ax.set_ylim(0, 110)
    ax.legend(fontsize=10)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("graph1_hit_rate_comparison.png", dpi=150)
    plt.show()
    print("Graph 1 saved!")


# ─────────────────────────────────────────
# Graph 2 — Hit Rate vs Cache Size
# ─────────────────────────────────────────
def plot_cache_size_effect():
    cache_sizes  = [4, 8, 16, 32, 64]
    colors       = ["#e74c3c", "#3498db", "#2ecc71"]
    cache_labels = ["Direct Mapped", "Set Associative", "Fully Associative"]

    # use mixed pattern for this test
    pg      = PatternGenerator()
    pattern = pg.mixed(200, 256)

    dm_rates = []
    sa_rates = []
    fa_rates = []

    for size in cache_sizes:
        dm = DirectMappedCache(num_lines=size, block_size=4)
        sa = SetAssociativeCache(num_sets=max(1, size//4), ways=4, block_size=4)
        fa = FullyAssociativeCache(num_lines=size, block_size=4)

        for addr in pattern:
            dm.access(addr)
            sa.access(addr)
            fa.access(addr)

        dm_rates.append(dm.hit_rate())
        sa_rates.append(sa.hit_rate())
        fa_rates.append(fa.hit_rate())

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(cache_sizes, dm_rates, "o-", color=colors[0],
            label="Direct Mapped",    linewidth=2, markersize=8)
    ax.plot(cache_sizes, sa_rates, "s-", color=colors[1],
            label="Set Associative",  linewidth=2, markersize=8)
    ax.plot(cache_sizes, fa_rates, "^-", color=colors[2],
            label="Fully Associative", linewidth=2, markersize=8)

    # add value labels on points
    for x, y in zip(cache_sizes, dm_rates):
        ax.annotate(f"{y:.0f}%", (x, y),
                    textcoords="offset points",
                    xytext=(0, 10), ha="center", fontsize=8)
    for x, y in zip(cache_sizes, sa_rates):
        ax.annotate(f"{y:.0f}%", (x, y),
                    textcoords="offset points",
                    xytext=(0, 10), ha="center", fontsize=8)
    for x, y in zip(cache_sizes, fa_rates):
        ax.annotate(f"{y:.0f}%", (x, y),
                    textcoords="offset points",
                    xytext=(0, -18), ha="center", fontsize=8)

    ax.set_xlabel("Cache Size (lines)", fontsize=12)
    ax.set_ylabel("Hit Rate (%)", fontsize=12)
    ax.set_title("Hit Rate vs Cache Size (Mixed Access Pattern)",
                 fontsize=14, fontweight="bold")
    ax.set_xticks(cache_sizes)
    ax.set_xticklabels([f"{s} lines\n({s*4}B)" for s in cache_sizes])
    ax.set_ylim(0, 110)
    ax.legend(fontsize=10)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("graph2_cache_size_effect.png", dpi=150)
    plt.show()
    print("Graph 2 saved!")


# ─────────────────────────────────────────
# Graph 3 — Hit vs Miss Pie Charts
# ─────────────────────────────────────────
def plot_pie_charts(results):
    pattern     = "Mixed"
    cache_types = ["Direct Mapped", "Set Associative", "Fully Associative"]
    colors_hit  = ["#e74c3c", "#3498db", "#2ecc71"]
    colors_miss = ["#fadbd8", "#d6eaf8", "#d5f5e3"]

    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    fig.suptitle(f"Hit vs Miss Distribution — {pattern} Pattern",
                 fontsize=14, fontweight="bold")

    for ax, cache_type, c_hit, c_miss in zip(
            axes, cache_types, colors_hit, colors_miss):

        stats    = results[pattern][cache_type]
        hits     = stats["hits"]
        misses   = stats["misses"]
        hit_rate = stats["hit_rate"]

        wedges, texts, autotexts = ax.pie(
            [hits, misses],
            labels=["Hits", "Misses"],
            colors=[c_hit, c_miss],
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"edgecolor": "white", "linewidth": 2}
        )
        for text in autotexts:
            text.set_fontsize(11)
            text.set_fontweight("bold")

        ax.set_title(f"{cache_type}\n{hits} hits / {misses} misses",
                     fontsize=11, fontweight="bold")

    plt.tight_layout()
    plt.savefig("graph3_hit_miss_pie.png", dpi=150)
    plt.show()
    print("Graph 3 saved!")


# ─────────────────────────────────────────
# Graph 4 — Heatmap of hit rates
# ─────────────────────────────────────────
def plot_heatmap(results):
    patterns    = list(results.keys())
    cache_types = ["Direct Mapped", "Set Associative", "Fully Associative"]

    data = np.array([
        [results[p][ct]["hit_rate"] for ct in cache_types]
        for p in patterns
    ])

    fig, ax = plt.subplots(figsize=(9, 6))
    im = ax.imshow(data, cmap="RdYlGn", aspect="auto", vmin=0, vmax=100)

    ax.set_xticks(range(len(cache_types)))
    ax.set_yticks(range(len(patterns)))
    ax.set_xticklabels(cache_types, fontsize=11)
    ax.set_yticklabels(patterns, fontsize=11)

    # add text annotations inside cells
    for i in range(len(patterns)):
        for j in range(len(cache_types)):
            ax.text(j, i, f"{data[i,j]:.0f}%",
                    ha="center", va="center",
                    fontsize=13, fontweight="bold",
                    color="black")

    plt.colorbar(im, ax=ax, label="Hit Rate (%)")
    ax.set_title("Cache Hit Rate Heatmap\n(Green = Better, Red = Worse)",
                 fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig("graph4_heatmap.png", dpi=150)
    plt.show()
    print("Graph 4 saved!")


# ─────────────────────────────────────────
# Run all graphs
# ─────────────────────────────────────────
print("Generating all graphs...\n")
plot_hit_rate_comparison(all_results)
plot_cache_size_effect()
plot_pie_charts(all_results)
plot_heatmap(all_results)
print("\nAll 4 graphs generated and saved!")