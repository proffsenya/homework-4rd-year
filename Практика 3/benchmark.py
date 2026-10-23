import random
import time
from typing import Callable

from orders import Order, generate_orders


def measure_seconds(algorithm: Callable[[list[Order], float], dict], orders: list[Order], min_amount: float = 50.0) -> float:
    start = time.perf_counter()
    algorithm(orders, min_amount)
    return time.perf_counter() - start


def print_table_header():
    print(f"{'N':>10} | {'время, с':>12}")
    print("-" * 25)


def print_row(n: int, seconds: float):
    print(f"{n:>10} | {seconds:>12.4f}")


def run_benchmark(algorithm: Callable[[list[Order], float], dict], sizes: list[int], seed: int = 42) -> list[tuple[int, float]]:
    results = []
    print_table_header()
    for n in sizes:
        random.seed(seed)
        orders = generate_orders(n)
        seconds = measure_seconds(algorithm, orders)
        print_row(n, seconds)
        results.append((n, seconds))
    return results
