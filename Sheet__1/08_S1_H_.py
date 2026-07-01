import math

a,b=map(int,input().split())

num=a/b
floor = math.floor(num)
ceil = math.ceil(num)
round = math.floor(num + 0.5)

print(f"floor {a} / {b} = {floor}")
print(f"ceil {a} / {b} = {ceil}")
print(f"round {a} / {b} = {round}")
