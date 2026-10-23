"""
Вариант 8 (Оптимизированный).
Оптимизация: использование dict для разреженных данных, отказ от копий.
"""
import random

def sparse_table_optimized(n: int) -> tuple[int, float]:
    table = []
    for i in range(n):
        # Используем словарь для хранения только ненулевых элементов
        row = {}
        for _ in range(3):
            idx = random.randint(0, 99)
            row[idx] = random.random()
        table.append(row)
    
    # Копия table2 удалена, так как она избыточна
    
    s = 0.0
    for row in table:
        # Суммируем только значения, игнорируя "нули" (которых нет в словаре)
        s += sum(row.values())
        
    return len(table), s

def run_task(n: int):
    return sparse_table_optimized(n)

if __name__ == "__main__":
    random.seed(42)
    for n in [5_000, 10_000, 20_000, 40_000, 80_000]:
        res = run_task(n)
        print(f"N={n:>7}  result={res}")