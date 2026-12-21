class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        ls = self.map[key]
        left = 0
        right = len(ls) - 1
        res = ""
        while left <= right:
            middle = left + (right - left) // 2
            if ls[middle][1] <= timestamp:
                left = middle + 1
                res = ls[middle][0]
            else:
                right = middle - 1
        return res