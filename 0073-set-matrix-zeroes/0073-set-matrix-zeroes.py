class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = len(matrix)
        cols = len(matrix[0])

        zero_rows = []
        zero_cols = []

        # Find all zero positions
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    zero_rows.append(i)
                    zero_cols.append(j)

        # Make rows zero
        for i in zero_rows:
            for j in range(cols):
                matrix[i][j] = 0

        # Make columns zero
        for j in zero_cols:
            for i in range(rows):
                matrix[i][j] = 0