def firstUniqChar(s: str) -> int:
    from collections import Counter

    freq = Counter(s)  # рахуємо кількість кожного символу

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1
print(firstUniqChar("leopard"))      # 👉 0
print(firstUniqChar("loveleopard"))  # 👉 2
print(firstUniqChar("aabb"))         # 👉 -1
