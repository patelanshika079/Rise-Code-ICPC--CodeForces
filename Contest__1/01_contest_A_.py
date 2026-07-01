X,P=map(float,input().split())
#x is discount ,P is price after discount

discount=P / (1-X/100)

print(f"{discount:.2f}")