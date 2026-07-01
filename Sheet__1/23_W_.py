
A,S,B,Q,C= input().split()

A=int(A)
S=str(S)
B=int(B)
C=int(C)

if S=='+':
    if A + B ==C:
        print("Yes")
    else:
        print(A+B)    
    
elif S=='-':
    if A - B == C:
        print("Yes")
    else:
        print(A-B)    
else:
    if S=='*':
        if A * B == C:
            print("Yes")
        else:
            print(A * B)     