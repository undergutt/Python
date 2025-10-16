#Вариант 6
x = []
sum = 0

for i in range(10):
    x.append(int(input()))

for i in range(10):
    if x[i] > 5:
        sum += x[i]

print('сумма =', sum)