from concurrent.futures import ThreadPoolExecutor as Pool, as_completed

from utils import calculate_time


def compute_element(
        start_row: int, end_row: int,
        A: list[list[int]], B: list[list[int]]):
    columns_A = len(A[0])
    columns_B = len(B[0])
    result = []
    for row in range(start_row, end_row):
        row_result = []
        for column in range(columns_B):
            value = sum(
                A[row][k] * B[k][column]
                for k in range(columns_A)
            )
            row_result.append(value)

        result.append((row, row_result))

    return result


@calculate_time
def matrix_multiply_parallel(A: list[list[int]], B: list[list[int]], workers=4):
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])
    if cols_A != rows_B:
        raise ValueError("Dimensões incompatíveis para multiplicação")

    result = [
        [0 for _ in range(cols_B)]
        for _ in range(rows_A)
    ]
    chunk_size = (rows_A + workers - 1) // workers  # Tamanho do chunk para cada worker
    print(f'[*] chunk size: {chunk_size}')
    chunks = [
        (idx, min(idx + chunk_size, rows_A))
        for idx in range(0, rows_A, chunk_size)
    ]

    with Pool(workers) as executor:
        futures = [
            executor.submit(compute_element, start, end, A, B)
            for start, end in chunks
        ]
        for f in as_completed(futures):
            block = f.result()
            for row_idx, row_result in block:
                result[row_idx] = row_result

    return result
