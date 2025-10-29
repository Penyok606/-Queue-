from collections import deque

class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        # Видаляємо запити старші за t - 3000
        while self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)
recentCounter = RecentCounter()
print(recentCounter.ping(1))     # [1] → 1
print(recentCounter.ping(100))   # [1, 100] → 2
print(recentCounter.ping(3001))  # [1, 100, 3001] → 3
print(recentCounter.ping(3002))  # [100, 3001, 3002] → 3
