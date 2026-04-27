from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys
from time import perf_counter
from typing import Callable, Generic, Iterable, TypeVar

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from id001_two_sum.hash_table import HashTable
from id001_two_sum.python_dict_hash_table import PythonDictHashTable
from id001_two_sum.chaining_hash_table import ChainingHashTable
from id001_two_sum.open_addressing_hash_table import OpenAddressingHashTable

T = TypeVar("T")


@dataclass(frozen=True)
class BenchmarkCase:
    name: str
    factory: Callable[[], HashTable[int, int]]


@dataclass(frozen=True)
class BenchmarkResult:
    case_name: str
    item_count: int
    operation: str
    seconds: float
    ops_per_second: float


def timed(operation: Callable[[], T]) -> tuple[T, float]:
    start = perf_counter()
    result = operation()
    end = perf_counter()
    return result, end - start


def benchmark_put(factory: Callable[[], HashTable[int, int]], keys: list[int]) -> float:
    table = factory()
    _, seconds = timed(lambda: [table.put(key, key) for key in keys])
    return seconds


def benchmark_get_hit(factory: Callable[[], HashTable[int, int]], keys: list[int]) -> float:
    table = factory()
    for key in keys:
        table.put(key, key)
    _, seconds = timed(lambda: [table.get(key) for key in keys])
    return seconds


def benchmark_update(factory: Callable[[], HashTable[int, int]], keys: list[int]) -> float:
    table = factory()
    for key in keys:
        table.put(key, key)
    _, seconds = timed(lambda: [table.put(key, key + 1) for key in keys])
    return seconds


def benchmark_delete(factory: Callable[[], HashTable[int, int]], keys: list[int]) -> float:
    table = factory()
    for key in keys:
        table.put(key, key)
    _, seconds = timed(lambda: [table.delete(key) for key in keys])
    return seconds


def benchmark_mixed(factory: Callable[[], HashTable[int, int]], keys: list[int]) -> float:
    table = factory()

    def run() -> None:
        for key in keys:
            table.put(key, key)
        for key in keys:
            _ = table.get(key)
        for key in keys[::2]:
            table.put(key, key + 1)
        for key in keys[::3]:
            table.delete(key)

    _, seconds = timed(run)
    return seconds


def average(values: Iterable[float]) -> float:
    values = list(values)
    return sum(values) / len(values)


def run_benchmarks(
    cases: list[BenchmarkCase],
    item_counts: list[int] | None = None,
    repeats: int = 5,
) -> list[BenchmarkResult]:
    if item_counts is None:
        item_counts = [1_000, 10_000, 100_000, 1_000_000]

    operations = {
        "put": benchmark_put,
        "get_hit": benchmark_get_hit,
        "update": benchmark_update,
        "delete": benchmark_delete,
        "mixed": benchmark_mixed,
    }

    results: list[BenchmarkResult] = []
    for item_count in item_counts:
        keys = list(range(item_count))
        for case in cases:
            for operation_name, benchmark in operations.items():
                samples = [benchmark(case.factory, keys) for _ in range(repeats)]
                seconds = average(samples)
                op_count = item_count
                if operation_name == "mixed":
                    op_count = item_count * 3 + len(keys[::2]) + len(keys[::3])
                results.append(
                    BenchmarkResult(
                        case_name=case.name,
                        item_count=item_count,
                        operation=operation_name,
                        seconds=seconds,
                        ops_per_second=op_count / seconds,
                    )
                )
    return results


def print_results(results: list[BenchmarkResult]) -> None:
    print(
        f"{'implementation':<24} {'n':>10} {'operation':<10} {'seconds':>12} {'ops/s':>14}"
    )
    print("-" * 76)
    for result in results:
        print(
            f"{result.case_name:<24} "
            f"{result.item_count:>10,} "
            f"{result.operation:<10} "
            f"{result.seconds:>12.6f} "
            f"{result.ops_per_second:>14,.0f}"
        )


def default_cases() -> list[BenchmarkCase]:
    return [
        BenchmarkCase("python_dict", PythonDictHashTable),
        BenchmarkCase("chaining", ChainingHashTable),
        # BenchmarkCase("open_addressing", OpenAddressingHashTable),
    ]


if __name__ == "__main__":
    results = run_benchmarks(default_cases())
    print_results(results)
