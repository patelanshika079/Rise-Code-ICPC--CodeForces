def n_times():
    T = int(input())
    for i in range(T):
        N,num = input().split()
        N=int(N)
    
        for i in range(1,N+1):
            if i==N:
                print(f"{num}")
            else:
                print(f"{num}",end=" ")
n_times()
