class TimeMap:

    # kinda sounds like a hash table + binary search values approach

    def __init__(self):
        self.values = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.values:
            self.values[key] = []
        self.values[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.values:
            return ""
        
        arr = self.values[key]
        l, r = 0, len(arr)
        while l < r:
            mid = l + (r - l) // 2
            if arr[mid][0] <= timestamp:
                l = mid + 1
            else:
                r = mid

        if l == 0:
            return ""
        return arr[l-1][1]
