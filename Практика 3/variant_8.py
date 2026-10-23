import random

from aggregation import filter_and_aggregate, filter_and_aggregate_brute_force
from benchmark import measure_seconds, print_table_header, print_row, run_benchmark
from correctness import run_all_checks
from orders import generate_orders


def run_task(n: int, algorithm=filter_and_aggregate):
    orders = generate_orders(n)
    agg = algorithm(orders, min_amount=50.0)
    total_count = sum(v["count"] for v in agg.values())
    return total_count, len(agg)


if __name__ == "__main__":
    print("=== Проверка корректности (brute force vs оптимизированная версия) ===")
    all_passed = run_all_checks()
    print()

    print("=== Пример из исходного задания (оптимизированный алгоритм) ===")
    random.seed(42)
    for n in [2000, 5000, 10000]:
        res = run_task(n)
        print(f"N={n:6d}  result={res}")
    print()

    print("=== Замер: старый алгоритм O(n^2), brute force ===")
    brute_force_sizes = [2000, 5000, 10000, 20000, 40000, 80000]
    run_benchmark(filter_and_aggregate_brute_force, brute_force_sizes)
    print()

    print("=== Замер: новый алгоритм O(n), dict/set ===")
    fast_sizes = [2000, 5000, 10000, 50000, 200000, 1000000]
    run_benchmark(filter_and_aggregate, fast_sizes)
    print()

    print("=== Прямое сравнение на одинаковых N ===")
    common_sizes = [2000, 5000, 10000, 20000, 40000, 80000]
    print(f"{'N':>10} | {'brute, с':>12} | {'fast, с':>12}")
    print("-" * 40)
    for n in common_sizes:
        random.seed(42)
        orders = generate_orders(n)
        brute_seconds = measure_seconds(filter_and_aggregate_brute_force, orders)
        fast_seconds = measure_seconds(filter_and_aggregate, orders)
        print(f"{n:>10} | {brute_seconds:>12.4f} | {fast_seconds:>12.4f}")
