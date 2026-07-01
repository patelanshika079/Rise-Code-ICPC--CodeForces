S = input().strip()        
N = int(input())           
num = list(map(int, input().split()))   

for x in num:
    print(S * x)