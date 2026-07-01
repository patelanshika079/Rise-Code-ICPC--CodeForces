words = input().split()
lst = []

for ch in words:
    lst.append(ch[::-1])
print(' '.join(lst))


