class TimeMap:

    # kinda sounds like a hash table + binary search values approach

    def __init__(self):
        self.values = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.values:
            self.values[key].append((value, timestamp))
        else:
            self.values[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if key in self.values:
            n = len(self.values[key])
            l, r = 0, n-1
            idx = -1
            while l <= r:
                mid = l + (r - l) // 2
                if self.values[key][mid][1] <= timestamp:
                    idx = mid
                    l = mid + 1
                else:
                    r = mid - 1

            if idx > -1:
                return self.values[key][idx][0]
            else:
                return ""
        else:
            return ""
