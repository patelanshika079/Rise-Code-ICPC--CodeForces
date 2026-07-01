n=int(input())
num=list(map(int,input().split()))
count=0
for i in num:
    if i+1 in num:
        count=count+1

print(count)        