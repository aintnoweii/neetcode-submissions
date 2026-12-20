class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        LEN = 9

        # Check rows
        for row in board:
            row_map = {}
            for elem in row:
                if elem == ".":
                    continue

                if int(elem) in row_map:
                    return False
                else:
                    row_map[int(elem)] = 1
        
        # Check columns
        for j in range(LEN):
            col_map = {}
            for i in range(LEN):
                elem = board[i][j]
                if elem == ".":
                    continue

                if int(elem) in col_map:
                    return False
                else:
                    col_map[int(elem)] = 1

        # Check squares
        nested_map = defaultdict(dict) 
        for i in range(LEN):
            for j in range(LEN):
                if board[i][j] == ".":
                    continue
                key = (i//3, j//3)
                if board[i][j] in nested_map[key]:
                    return False
                nested_map[key][board[i][j]] = 1

        return True