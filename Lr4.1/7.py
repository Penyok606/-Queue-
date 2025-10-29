from collections import deque

def maxSlidingWindow(nums, k):
    if not nums:
        return []

    q = deque()  # індекси потенційних максимумів
    res = []

    for i, num in enumerate(nums):
        # видаляємо індекси, які не вікно
        while q and q[0] < i - k + 1:
            q.popleft()

        # видаляємо менші значення з кінця
        while q and nums[q[-1]] < num:
            q.pop()

        q.append(i)

        # записуємо результат, коли перше повне вікно сформоване
        if i >= k - 1:
            res.append(nums[q[0]])

    return res
print(maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3))  # 👉 [3,3,5,5,6,7]
print(maxSlidingWindow([1], 1))                  # 👉 [1]
