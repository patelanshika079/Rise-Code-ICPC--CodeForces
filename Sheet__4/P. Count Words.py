s = input()
count = 0
word = ''

for ch in s:
    if ch.isalpha():
        word = word + ch
    else:
        if word:
            count =count+ 1
            word = ''
if word:
    count = count+1

print(count)


 