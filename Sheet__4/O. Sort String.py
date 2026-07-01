n = int(input())
s = input()

for ch in 'abcdefghijklmnopqrstuvwxyz':
    print(ch * s.count(ch), end='')
print()
# memory limit exceeded on test 3