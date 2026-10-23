import random
from dataclasses import dataclass


@dataclass
class Order:
    id: int
    user_id: int
    amount: float
    status: str
    category: str


def generate_orders(n: int) -> list[Order]:
    statuses = ["completed", "pending", "cancelled", "completed", "completed"]
    categories = ["electronics", "books", "clothing", "food", "other"]
    orders = []
    for i in range(n):
        orders.append(Order(
            id=i,
            user_id=random.randint(1, n // 5 + 10),
            amount=round(random.uniform(5, 500), 2),
            status=random.choice(statuses),
            category=random.choice(categories),
        ))
    return orders
