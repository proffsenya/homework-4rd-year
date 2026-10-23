from collections import defaultdict

from orders import Order


def filter_and_aggregate_brute_force(orders: list[Order], min_amount: float) -> dict:
    # Исходная реализация (вариант 8): несколько последовательных проходов
    # по спискам и проверки "x in list" (O(k) каждая), которые внутри цикла
    # по категориям превращают агрегацию в O(n^2). Сложность: O(n^2).
    filtered = []
    for o in orders:
        if o.amount >= min_amount:
            filtered.append(o)
    completed = []
    for o in filtered:
        if o.status == "completed":
            completed.append(o)
    categories = []
    for o in completed:
        if o.category not in categories:
            categories.append(o.category)
    result = {}
    for cat in categories:
        cat_orders = []
        for o in completed:
            if o.category == cat:
                cat_orders.append(o)
        total = 0.0
        for o in cat_orders:
            total += o.amount
        avg = total / len(cat_orders) if cat_orders else 0.0
        users = []
        for o in cat_orders:
            if o.user_id not in users:
                users.append(o.user_id)

        result[cat] = {
            "count": len(cat_orders),
            "total": total,
            "avg": avg,
            "unique_users": len(users),
        }
    return result


def filter_and_aggregate(orders: list[Order], min_amount: float) -> dict:
    # Оптимизированная реализация: один проход по заказам, группировка
    # через dict + set (амортизированно O(1) на вставку/проверку).
    # Сложность: O(n).
    stats: dict[str, dict] = defaultdict(lambda: {"count": 0, "total": 0.0, "users": set()})

    for o in orders:
        if o.amount >= min_amount and o.status == "completed":
            entry = stats[o.category]
            entry["count"] += 1
            entry["total"] += o.amount
            entry["users"].add(o.user_id)

    result = {}
    for cat, entry in stats.items():
        count = entry["count"]
        total = entry["total"]
        avg = total / count if count else 0.0
        result[cat] = {
            "count": count,
            "total": total,
            "avg": avg,
            "unique_users": len(entry["users"]),
        }
    return result
