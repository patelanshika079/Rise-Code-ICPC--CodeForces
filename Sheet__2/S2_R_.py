while True:
    N, M = map(int, input().split())

    if N <= 0 or M <= 0:
        break


    if N < M:
        start = N
        end = M
    else:
        start = M
        end = N

    total = 0
    for x in range(start, end + 1):
        print(x, end=" ")
        total += x

    print("sum =" + str(total))
