import math
A,B,C,D = map(int,input().split())

x =  B*math.log(A)
y = D*math.log(C)

if x > y:
    print("YES")
else:
    print("NO")    
