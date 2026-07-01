
X=input()
if '.' in X:
    a,b=X.split('.')
    if int(b) == 0:
        print("int",a)
    else:
        print("float",a,'0.'+b)
else:
    print("int ",X)    