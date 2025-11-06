#Вариант 6
n = int(input())
A = []

for i in range (n):
    B = []
    for i in range(n):
        B.append(int(input()))
    A.append(B)

def find_max_in_any_line(list):
    for i in range(len(list)):
        max = 0
        for j in range(len(list[i])):
            if max < list[i][j]:
                max = list[i][j]
        print(max, f' - максимальное число на {i+1}-ой линии')

def find_min_in_any_column(list):
    for j in range(len(list)):
        min = list[0][j]
        for i in range(len(list)):
            if min > list[i][j]:
                min = list[i][j]
        print(min, f' - минимальное число на {j+1}-ом столбце')
