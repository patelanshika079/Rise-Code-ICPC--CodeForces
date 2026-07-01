n, k = map(int, input().split())
num = list(map(int, input().split()))
num.sort(reverse=True)

sum = 0
for i in range(k):
    if num[i] > 0:
        sum += num[i]
print(sum)
