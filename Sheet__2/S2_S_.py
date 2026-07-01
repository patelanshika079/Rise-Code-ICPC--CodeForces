T = int(input())

for i in range(T):
    X, Y = map(int, input().split())

    if X > Y:
        X, Y = Y, X
    total = 0
    for num in range(X + 1, Y):
        if num % 2 == 1:    
            total += num

    print(total)
