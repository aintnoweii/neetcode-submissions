class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        LEN = 9
        rows = [0] * LEN
        cols = [0] * LEN
        squares = [0] * LEN

        for r in range(LEN):
            for c in range(LEN):
                elem = board[r][c]
                if elem == ".":
                    continue
                val = 1 << (int(elem) - 1)
                if (rows[r] & val or
                    cols[c] & val or
                    squares[(r // 3) * 3 + c // 3] & val):
                    return False
                rows[r] |= val
                cols[c] |= val
                squares[(r // 3) * 3 + c // 3] |= val
        return True
