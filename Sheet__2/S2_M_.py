# Input
A, B = map(int, input().split())
if A > B:
    A, B = B, A

found = False
for num in range(A, B + 1):
    num_str = str(num)
    lucky = True
    for digit in num_str:
        if digit != '4' and digit != '7':
            lucky = False
            break
    if lucky:
        print(num, end=" ")
        found = True

if not found:
    print(-1)
