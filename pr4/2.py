#9
n = int(input())
a = 0
b = 1
sum = 1
for i in range(1, n):
    c = a
    a = b
    b = a + c
    sum += b

print(sum)