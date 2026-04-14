from parallel import matrix_multiply_parallel
from sequential import matrix_multiply_sequential
from utils import generate_matrices


def main():
    print('Start')
    args = generate_matrices()
    for A, B in args:
        row_a_size, column_a_size, row_b_size, column_b_size = len(A), len(A[0]), len(B), len(B[0])
        print(f"{row_a_size}x{column_a_size} * {row_b_size}x{column_b_size} = {row_a_size}x{column_b_size}")
        matrix_multiply_sequential(A, B)
        matrix_multiply_parallel(A, B)


if __name__ == '__main__':
    main()
