from random import randint
from datetime import datetime


def calculate_time(func):
    """
    Decorator para ver quanto tempo passou em uma
    função
    """
    def wrapper(*args, **kwargs):
        start = datetime.now()
        result = func(*args, **kwargs)
        end = datetime.now()
        diff = end - start
        print(f'[*] {func.__name__} diff time: {diff} {diff.total_seconds()}')
        return result

    return wrapper


Matrix = list[list[int]]
def generate_matrices() -> list[tuple[Matrix, Matrix]]:
    sizes = [
        (10, 5, 8),       # resultado 10x8
        (120, 110, 130),   # resultado 120x130
        (300, 500, 200),  # resultado 300x200
        (1000, 900, 1200), # resultado 1000x1200
        (1600, 1720, 1800)  # resultado 1600x1800
    ]
    matrices = []
    for rows_a, cols_a, cols_b in sizes:
        A = [[randint(0, 9) for _ in range(cols_a)] for _ in range(rows_a)]
        B = [[randint(0, 9) for _ in range(cols_b)] for _ in range(cols_a)]
        matrices.append((A, B))
    return matrices

