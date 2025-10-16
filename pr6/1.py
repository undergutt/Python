#Вариант 6
x = []
max = 0
count_1 = 0
count_2 = 0
count_3 = 0
for i in range(10):
    x.append(int(input()))

for i in range(10):
    if x[i-1] < x[i]:
        a = x[i]
        if max < a:
            max = a

for i in range(10):
    if max > x[i]:
        print(f'{max} > {x[i]}')
        count_1 += 1
    elif max == x[i]:
        print(f'{max} = {x[i]}')
        count_2 += 1
    else:
        print(f'{max} < {x[i]}')
        count_3 += 1
    
print(f'{count_1} - меньших максимального')
print(f'{count_2} - равных максимальному')
print(f'{count_3} - больших максимального')