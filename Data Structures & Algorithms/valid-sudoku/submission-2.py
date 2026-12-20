class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_map = defaultdict(set)
        col_map = defaultdict(set)
        square_map = defaultdict(set)

        LEN = 9
        for r in range(LEN):
            for c in range(LEN):
                elem = board[r][c]
                if elem == ".":
                    continue
                if (elem in row_map[r] or
                    elem in col_map[c] or
                    elem in square_map[(r // 3, c // 3)]):
                    return False
                row_map[r].add(elem)
                col_map[c].add(elem)
                square_map[(r // 3, c // 3)].add(elem)
        return True
        