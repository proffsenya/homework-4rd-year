import random

from aggregation import filter_and_aggregate, filter_and_aggregate_brute_force
from orders import Order, generate_orders


def run_all_checks() -> bool:
    all_passed = True

    # 1. Заранее известные вручную составленные данные.
    manual_orders = [
        Order(id=1, user_id=1, amount=100.0, status="completed", category="books"),
        Order(id=2, user_id=2, amount=40.0, status="completed", category="books"),   # amount < 50, отфильтруется
        Order(id=3, user_id=1, amount=200.0, status="completed", category="books"),  # тот же user_id=1
        Order(id=4, user_id=3, amount=80.0, status="pending", category="books"),     # status != completed
        Order(id=5, user_id=4, amount=150.0, status="completed", category="food"),
        Order(id=6, user_id=5, amount=60.0, status="cancelled", category="food"),    # status != completed
    ]
    expected = {
        "books": {"count": 2, "total": 300.0, "avg": 150.0, "unique_users": 1},
        "food": {"count": 1, "total": 150.0, "avg": 150.0, "unique_users": 1},
    }
    brute = filter_and_aggregate_brute_force(manual_orders, min_amount=50.0)
    fast = filter_and_aggregate(manual_orders, min_amount=50.0)
    passed = brute == expected and fast == expected
    all_passed &= passed
    print(f"[{'OK ' if passed else 'FAIL'}] ручной набор данных: brute={brute} fast={fast}")

    # 2. Пустой список заказов.
    brute_empty = filter_and_aggregate_brute_force([], min_amount=50.0)
    fast_empty = filter_and_aggregate([], min_amount=50.0)
    passed = brute_empty == {} and fast_empty == {}
    all_passed &= passed
    print(f"[{'OK ' if passed else 'FAIL'}] пустой список: brute={brute_empty} fast={fast_empty}")

    # 3. Случайные наборы данных разного размера — сверяем старую и новую реализацию между собой.
    random.seed(123)
    for n in (0, 1, 50, 500, 3000):
        orders = generate_orders(n)
        brute_res = filter_and_aggregate_brute_force(orders, min_amount=50.0)
        fast_res = filter_and_aggregate(orders, min_amount=50.0)
        passed = brute_res == fast_res
        all_passed &= passed
        print(f"[{'OK ' if passed else 'FAIL'}] случайные данные N={n}: совпадение результатов = {passed}")

    return all_passed


if __name__ == "__main__":
    ok = run_all_checks()
    print("\nВсе тесты пройдены, результаты алгоритмов совпадают." if ok else "\nЕСТЬ РАСХОЖДЕНИЯ!")
