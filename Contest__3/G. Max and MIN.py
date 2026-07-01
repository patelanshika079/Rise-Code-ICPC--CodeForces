def max_min():
    n = int(input())
    num = list(map(int, input().split()))
    maximum = max(num)
    minimum = min(num)
    print(f"{minimum} {maximum}")

max_min()
