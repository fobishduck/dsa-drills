"""Week 10 Homework: Complexity Measurement Lab.

Empirically measures, plots, and classifies the time complexity of four functions.
"""

from __future__ import annotations

import timeit
from functools import partial

import matplotlib.pyplot as plt


def get_first(arr: list[int]) -> int:
    """Return the first element of the list.

    Time Complexity: O(1) — indexing into a Python list takes constant time
    regardless of the list's length.
    """
    return arr[0]


def sum_list(arr: list[int]) -> int:
    """Return the sum of all elements in the list.

    Time Complexity: O(n) — the loop visits every element in the list exactly once,
    so execution time grows linearly with input size.
    """
    total = 0
    for value in arr:
        total += value
    return total


def count_pairs(arr: list[int]) -> int:
    """Return the total number of unordered pairs in the list.

    Time Complexity: O(n^2) — the nested loops compare every element against every
    subsequent element, causing work to grow quadratically as n increases.
    """
    count = 0
    n = len(arr)
    for i in range(n):
        for _j in range(i + 1, n):
            count += 1
    return count


def halve_number(n: int) -> int:
    """Count how many times n can be integer-divided by 2 before reaching 0.

    Time Complexity: O(log n) — dividing n in half on every iteration reduces the
    remaining value exponentially, requiring only logarithmic steps.
    """
    steps = 0
    while n > 0:
        n //= 2
        steps += 1
    return steps


def measure_all() -> None:
    """Run empirical timeit benchmarks and save the growth curves to growth_plot.png."""
    linear_sizes = [10, 100, 1_000, 10_000]
    quad_sizes = [10, 50, 100]
    log_sizes = [10**6, 10**9, 10**12, 10**18]

    reps_fast = 10_000
    reps_linear = 200
    reps_quad = 200

    first_times: list[float] = []
    sum_times: list[float] = []
    for size in linear_sizes:
        data = list(range(size))
        t_first = timeit.timeit(partial(get_first, data), number=reps_fast) / reps_fast
        t_sum = timeit.timeit(partial(sum_list, data), number=reps_linear) / reps_linear
        first_times.append(t_first * 1e6)  # microseconds
        sum_times.append(t_sum * 1e6)

    pair_times: list[float] = []
    for size in quad_sizes:
        data = list(range(size))
        t_pairs = timeit.timeit(partial(count_pairs, data), number=reps_quad) / reps_quad
        pair_times.append(t_pairs * 1e6)

    halve_times: list[float] = []
    for n_val in log_sizes:
        t_halve = timeit.timeit(partial(halve_number, n_val), number=reps_fast) / reps_fast
        halve_times.append(t_halve * 1e6)

    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    fig.suptitle("Empirical Big-O Growth Curves (Week 10 Lab)", fontsize=14, fontweight="bold")

    axes[0, 0].plot(linear_sizes, first_times, marker="o", color="#2563eb")
    axes[0, 0].set_title("get_first — O(1)")
    axes[0, 0].set_xlabel("Input size (n)")
    axes[0, 0].set_ylabel("Avg time (µs)")
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].plot(linear_sizes, sum_times, marker="o", color="#16a34a")
    axes[0, 1].set_title("sum_list — O(n)")
    axes[0, 1].set_xlabel("Input size (n)")
    axes[0, 1].set_ylabel("Avg time (µs)")
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].plot(quad_sizes, pair_times, marker="o", color="#dc2626")
    axes[1, 0].set_title("count_pairs — O(n²)")
    axes[1, 0].set_xlabel("Input size (n)")
    axes[1, 0].set_ylabel("Avg time (µs)")
    axes[1, 0].grid(True, alpha=0.3)

    axes[1, 1].plot(log_sizes, halve_times, marker="o", color="#9333ea")
    axes[1, 1].set_xscale("log")
    axes[1, 1].set_title("halve_number — O(log n)")
    axes[1, 1].set_xlabel("Input value (n, log scale)")
    axes[1, 1].set_ylabel("Avg time (µs)")
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("growth_plot.png", dpi=150)
    plt.close(fig)

    print("Saved growth_plot.png")


if __name__ == "__main__":
    measure_all()
