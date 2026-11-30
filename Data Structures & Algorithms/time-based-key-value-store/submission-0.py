class TimeMap:

    def __init__(self):
        self.maps = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.maps:
            self.maps[key] = []
        self.maps[key].append([value, timestamp])




    def get(self, key: str, timestamp: int) -> str:
        answer = ""
        if key not in self.maps:
            key1 = []
        else:
            key1 = self.maps[key]
        l, r = 0, len(key1) - 1

        while l <= r:
            mid = (l + r) // 2
            if key1[mid][1] <= timestamp:
                answer = key1[mid][0]
                l = mid + 1
            else:
                r = mid - 1
            
        return answer