#1 Блок Б

def find_max():
    n = int(input())
    if n == 0:
        return 0
    max1 = find_max()
    return max(n, max1)

