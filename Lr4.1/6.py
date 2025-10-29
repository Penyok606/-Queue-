def movesToStamp(stamp: str, target: str) -> list:
    t = list(target)
    s = list(stamp)
    n, m = len(t), len(s)
    res = []
    visited = [False] * (n - m + 1)
    changed = True

    def can_stamp(i):
        made_change = False
        for j in range(m):
            if t[i + j] != '?' and t[i + j] != s[j]:
                return False
            if t[i + j] != '?':
                made_change = True
        return made_change

    def do_stamp(i):
        for j in range(m):
            t[i + j] = '?'

    total_stamped = 0
    while total_stamped < n and changed:
        changed = False
        for i in range(n - m + 1):
            if not visited[i] and can_stamp(i):
                do_stamp(i)
                visited[i] = True
                res.append(i)
                total_stamped = t.count('?')
                changed = True

    if total_stamped != n:
        return []
    return res[::-1]  # перевертаємо, бо ми штампували у зворотньому порядку
print(movesToStamp("abc", "ababc"))       # 👉 [0, 2] або інший коректний варіант
print(movesToStamp("abca", "aabcaca"))    # 👉 [3, 0, 1] або інший варіант
