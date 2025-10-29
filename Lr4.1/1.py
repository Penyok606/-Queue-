def firstUniqChar(s: str) -> int:
    from collections import Counter

    freq = Counter(s)  # підрахунок кількості кожного символу

    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1
print(firstUniqChar("leopard"))      # 👉 0   (літера 'l')
print(firstUniqChar("loveleopard"))  # 👉 2   (літера 'v')
print(firstUniqChar("aabb"))         # 👉 -1  (усі повторюються)
