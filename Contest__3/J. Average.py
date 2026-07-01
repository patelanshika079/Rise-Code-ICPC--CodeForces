def average():
    n = int(input())
    num = list(map(float, input().split()))
    avg = sum(num) / n
    print(f"{avg:.7f}")
average()
