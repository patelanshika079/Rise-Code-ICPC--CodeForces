A, B = map(int, input().split())
gcd = 1

if A < B:
    limit = A
else:
    limit = B

for i in range(1, limit + 1):
    if A % i == 0 and B % i == 0:
        gcd = i
print(gcd)
