class NumMatrix:

    
    def __init__(self, matrix: List[List[int]]):
        ROW = len(matrix)
        COL = len(matrix[0])
        self.prefix = [[0] * (COL + 1) for _ in range(ROW + 1)]
        
        # current cell prefix = current cell + above + left - overlap
        for r in range(1, ROW + 1):
            for c in range(1, COL + 1):
                self.prefix[r][c] = matrix[r - 1][c - 1] + self.prefix[r - 1][c] + self.prefix[r][c - 1] - self.prefix[r - 1][c - 1]

    # O(1) time complexity
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1 
        # current prefix - left prefix - above prefix + overlap prefix

        # subtract by one because we don't want to remove a part of our answer
        curr_prefix = self.prefix[row2][col2]
        left_prefix = self.prefix[row2][col1 - 1]
        above_prefix = self.prefix[row1 - 1][col2]
        overlap = self.prefix[row1 - 1][col1 - 1]

        return curr_prefix - left_prefix - above_prefix + overlap

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)