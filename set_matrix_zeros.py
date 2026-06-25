from typing import List


def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        
        ROWS, COLS = len(matrix), len(matrix[0])
        first_row_has_zero = False        
        first_col_has_zero = False

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0

                    if r == 0:
                        first_row_has_zero = True
                    if c == 0:
                        first_col_has_zero = True
        
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
        
        if first_col_has_zero:
            for r in range(ROWS):
                matrix[r][0] = 0
        
        if first_row_has_zero:
            for c in range(COLS):
                matrix[0][c] = 0

def printMatrix(matrix: List[List[int]]) -> None:
    print("Original Matrix:")
    for row in matrix:
        print(row)
    
    setZeroes(None, matrix)
    
    print("\nMatrix after setting zeroes:")
    for row in matrix:
        print(row)

    print("\n" + "-"*30 + "\n")

if __name__ == "__main__":
    matrix = [
        [0]
    ]
    printMatrix(matrix)

    matrix = [
        [1]
    ]
    printMatrix(matrix)

    matrix = [
        [1, 0, 3, 4]
    ]
    printMatrix(matrix)

    matrix = [
        [1],
        [0],
        [3]
    ]
    printMatrix(matrix)

    matrix = [
        [1, 1, 1],
        [1, 0, 1],
        [1, 1, 1]
    ]
    printMatrix(matrix)

    matrix = [
        [0, 1, 2, 0],
        [3, 4, 5, 2],
        [1, 3, 1, 5]
    ]
    printMatrix(matrix)

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    printMatrix(matrix)
