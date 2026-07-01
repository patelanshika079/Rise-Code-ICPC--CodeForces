N = input().strip()
rev = N[::-1].lstrip('0')

if rev == "":
    rev = "0"
print(rev)
if N == N[::-1]:
    print("YES")
else:
    print("NO")
