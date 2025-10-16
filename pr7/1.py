#Вариант 6
def NOD(a: int,b: int) -> int:
    while a != 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    return a + b

def NOK(a: int,b: int) -> int:
    return (a*b)//NOD(a,b)

