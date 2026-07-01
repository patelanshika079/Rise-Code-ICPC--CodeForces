A, S, B = input().replace('+',' + ').replace('-',' - ').replace('*',' * ').replace('/',' / ').split()

A=int(A)
S=str(S)
B=int(B)

if S=='+':
    print(A+B)
elif S=='-':
    print(A-B)
elif S=='/':
    print(A//B)
else:
    if S=='*':
        print(A*B)            
