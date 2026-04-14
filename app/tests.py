import unittest

from parallel import matrix_multiply_parallel
from sequential import matrix_multiply_sequential

A = [[5, 2, 4, 3, 9],
 [4, 0, 7, 1, 2],
 [3, 9, 2, 4, 4],
 [0, 8, 8, 2, 8],
 [2, 9, 2, 4, 6],
 [1, 1, 3, 8, 4],
 [2, 6, 1, 6, 4],
 [0, 9, 6, 9, 3],
 [1, 6, 4, 4, 1],
 [5, 8, 7, 1, 9]]
B = [[9, 5, 7, 2, 2, 5, 5, 4],
 [7, 4, 1, 4, 9, 8, 8, 2],
 [4, 5, 1, 4, 5, 7, 5, 2],
 [5, 0, 3, 8, 7, 3, 0, 0],
 [5, 4, 7, 7, 5, 3, 4, 5]]
C = [[135, 89, 113, 121, 114, 105, 97, 77],
 [79, 63, 52, 58, 60, 78, 63, 40],
 [138, 77, 72, 110, 145, 125, 113, 54],
 [138, 104, 78, 136, 166, 150, 136, 72],
 [139, 80, 79, 122, 153, 126, 116, 60],
 [88, 40, 63, 110, 102, 70, 44, 32],
 [114, 55, 67, 108, 125, 95, 79, 42],
 [147, 78, 63, 153, 189, 150, 114, 45],
 [92, 53, 36, 81, 109, 96, 77, 29],
 [179, 128, 116, 141, 169, 168, 160, 95]]

class ParallelTest(unittest.TestCase):
    def test_shape(self):
        rows = len(A)
        cols = len(B[0])
        result = matrix_multiply_parallel(A, B)
        self.assertEqual(len(result), rows, "Deve ter o mesmo tamanho de linhas")
        self.assertEqual(len(result[0]), cols, "Deve ter o mesmo tamanho de colunas")

    def test_result(self):
        result = matrix_multiply_parallel(A, B)
        self.assertEqual(result, C)

class SequentialTest(unittest.TestCase):
    def test_shape(self):
        rows = len(A)
        cols = len(B[0])
        result = matrix_multiply_sequential(A, B)
        self.assertEqual(len(result), rows, "Deve ter o mesmo tamanho de linhas")
        self.assertEqual(len(result[0]), cols, "Deve ter o mesmo tamanho de colunas")

    def test_result(self):
        result = matrix_multiply_parallel(A, B)
        self.assertEqual(result, C)


if __name__ == '__main__':
    unittest.main()
