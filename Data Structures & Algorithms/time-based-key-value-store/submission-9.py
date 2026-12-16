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
        l, r = 0, len(arr) - 1
        idx = -1

        while l <= r:
            mid = l + (r - l) // 2
            if arr[mid][0] <= timestamp:
                idx = mid
                l = mid + 1
            else:
                r = mid - 1

        return arr[idx][1] if idx != -1 else ""
