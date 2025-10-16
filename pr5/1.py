#6

A = str(input())
count = 0
B = ''
for i in range(0,len(A)):
    if A[i] == 'a':
        B += ''
        count += 1
    else:
        B += A[i]
print(B)
print(f'{count} - количество удаленных символов')