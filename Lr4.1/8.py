from collections import deque

def constrainedSubsetSum(nums, k):
    n = len(nums)
    dp = [0] * n
    q = deque()  # зберігаємо індекси dp у спадному порядку
    max_sum = float('-inf')

    for i in range(n):
        # видаляємо елементи за межами k
        while q and q[0] < i - k:
            q.popleft()

        # dp[i] = nums[i] + max(0, dp[j])
        dp[i] = nums[i] + (dp[q[0]] if q and dp[q[0]] > 0 else 0)
        max_sum = max(max_sum, dp[i])

        # підтримуємо спадний порядок у deque
        while q and dp[i] >= dp[q[-1]]:
            q.pop()
        q.append(i)

    return max_sum
print(constrainedSubsetSum([10,2,-10,5,20], 2))  # 👉 37
print(constrainedSubsetSum([-1,-2,-3], 1))       # 👉 -1
print(constrainedSubsetSum([10,-2,-10,-5,20], 2))# 👉 23
