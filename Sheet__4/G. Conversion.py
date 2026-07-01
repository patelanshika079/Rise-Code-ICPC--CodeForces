s=input()
string=""
for i in s:
    if i==',':
        string=string+' '
    elif i.isupper():
        string=string+i.lower()
                
    elif i.islower():
        string=string+i.upper()
        
print(string)        
