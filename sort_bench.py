"""
Benchmark: insertion sort vs merge sort vs Python's Timsort (sorted).
Usage:
    python sort_bench.py
"""
from __future__ import annotations

import random
import timeit
import csv
from pathlib import Path
from typing import List, Callable, Dict

def insertion_sort(arr: List[int]) -> List[int]:
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)

def _merge(left: List[int], right: List[int]) -> List[int]:
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def timsort(arr: List[int]) -> List[int]:
    return sorted(arr)

def make_random(n: int, seed: int = 42) -> List[int]:
    rnd = random.Random(seed)
    return [rnd.randrange(-10**9, 10**9) for _ in range(n)]

def make_sorted(n: int) -> List[int]:
    return list(range(n))

def make_reversed(n: int) -> List[int]:
    return list(range(n, 0, -1))

def make_nearly_sorted(n: int, swaps: int = None, seed: int = 42) -> List[int]:
    if swaps is None:
        swaps = max(1, n // 10)
    arr = list(range(n))
    rnd = random.Random(seed)
    for _ in range(swaps):
        i = rnd.randrange(n)
        j = rnd.randrange(n)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def time_algo(func: Callable[[List[int]], List[int]], data: List[int], repeats: int = 5, number: int = 1) -> float:
    timer = timeit.Timer(lambda: func(data))
    best = min(timer.repeat(repeat=repeats, number=number))
    return best / number

def run_bench() -> Dict[str, Dict[str, Dict[int, float]]]:
    sizes = [1_000, 5_000, 10_000]
    patterns = {
        "random": make_random,
        "sorted": make_sorted,
        "reversed": make_reversed,
        "nearly_sorted": make_nearly_sorted,
    }
    algos = {
        "insertion": insertion_sort,
        "merge": merge_sort,
        "timsort": timsort,
    }

    results: Dict[str, Dict[str, Dict[int, float]]] = {}
    for pat_name, gen in patterns.items():
        results[pat_name] = {}
        for algo_name, algo_fn in algos.items():
            results[pat_name][algo_name] = {}
            for n in sizes:
                data = gen(n)
                repeats = 3 if (algo_name == "insertion" and n >= 5_000) else 5
                t = time_algo(algo_fn, data, repeats=repeats, number=1)
                results[pat_name][algo_name][n] = t
                print(f"{pat_name:14} {algo_name:10} n={n:6d} -> {t:.6f}s")
    return results

def save_results(results: Dict[str, Dict[str, Dict[int, float]]], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    csv_path = outdir / "bench_results.csv"
    md_path = outdir / "bench_results.md"

    sizes = sorted({n for pat in results.values() for algo in pat.values() for n in algo.keys()})

    with csv_path.open("w", newline="") as f:
        writer = csv.writer(f)
        header = ["pattern", "algorithm"] + [f"n={n}" for n in sizes]
        writer.writerow(header)
        for pattern, algos in results.items():
            for algo, data in algos.items():
                row = [pattern, algo] + [f"{data.get(n, float('nan')):.6f}" for n in sizes]
                writer.writerow(row)

    lines = ["# Sorting Benchmarks\n"]
    lines.append("| Pattern | Algorithm | " + " | ".join(f"n={n}" for n in sizes) + " |")
    lines.append("|---|---|" + "|".join(["---"] * len(sizes)) + "|")
    for pattern, algos in results.items():
        for algo, data in algos.items():
            row = [pattern, algo] + [f"{data.get(n, float('inf')):.6f}s" for n in sizes]
            lines.append("| " + " | ".join(row) + " |")
    md_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"[SAVED] {csv_path}")
    print(f"[SAVED] {md_path}")

if __name__ == "__main__":
    outdir = Path("artifacts")
    res = run_bench()
    save_results(res, outdir)
