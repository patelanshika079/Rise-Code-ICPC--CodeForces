A,B,C,D= map(int,input().split())


num=(A % 100) * (B % 100)
num1=(C % 100) * num
num2=(D % 100) * num1

print(f"{num2 % 100 :02d}")
