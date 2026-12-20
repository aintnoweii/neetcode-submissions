class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        total = m * n
        left = 0
        right = total - 1
        while left <= right:
            middle = left + (right - left) // 2
            guess = matrix[middle // n][middle % n] 
            if guess == target:
                return True
            elif guess < target:
                left = middle + 1
            else:
                right = middle - 1
        return False