n = int(input())
m = int(input())
A = []

for i in range (n):
        B = []
        for i in range(m):
            B.append(float(input()))
        A.append(B)
print(A)

if n*m % 2 == 0:
    print('Порядок не выполнен, N - нечетное число')
    for i in range(n):
        start = 0
        for j in range(m):
            if start != A[i][j]:
                start = A[i][j]
            else:
                print('Числа не должны повторяться')
else:
    B = [A[0][0], A[0][m-1], A[n-1][0], A[n-1][m-1]]
    max = 0
    for i in range(len(B)):
        if max < B[i]:
            max = B[i]
            
A[n//2][m//2] = max

print(A)