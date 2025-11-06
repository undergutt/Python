#6 Блок А 
def simple(n, divider=2):
    if n < 2:
        return 'NO'
    if n == 2:
        return 'YES'
    if n % divider == 0:
        return 'NO'
    if divider * divider > n:
        return 'YES'
    return simple(n, divider + 1)
