#9

text = ' ' + str(input()) + ' '
word = ' ' + str(input()) + ' ' 
count = 0

for i in range(0,len(text)):
    if text[i:i+len(word)] == word:
        count += 1

print(count)