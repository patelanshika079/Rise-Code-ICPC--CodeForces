
s = input()
letters = []
for ch in s:
    if ch not in letters:
        letters.append(ch)
letters.sort()
count = {}
for ch in s:
    if ch in count:
        count[ch] =count[ch]+ 1
    else:
        count[ch] = 1
for ch in letters:
    print(f"{ch} : {count[ch]}")
           