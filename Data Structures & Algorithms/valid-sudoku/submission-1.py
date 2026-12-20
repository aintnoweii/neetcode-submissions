class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        LEN = 9

        # Check rows
        for row in board:
            row_seen = set()
            for elem in row:
                if elem == ".":
                    continue

                if elem in row_seen:
                    return False
                else:
                    row_seen.add(elem)
        
        # Check columns
        for j in range(LEN):
            col_seen = set()
            for i in range(LEN):
                elem = board[i][j]
                if elem == ".":
                    continue

                if elem in col_seen:
                    return False
                else:
                    col_seen.add(elem)

        # Check squares
        seen = set()
        for i in range(LEN):
            for j in range(LEN):
                elem = board[i][j]
                if elem == ".":
                    continue
                key = (i//3, j//3, elem)
                if key in seen:
                    return False
                seen.add(key)

        return True