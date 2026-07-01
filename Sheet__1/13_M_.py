letter=input()
if letter.isdigit():    
    print("IS DIGIT")

elif letter.isalpha():
    print("ALPHA")
    if letter.isupper():
        print("IS CAPITAL")
    else:
        print("IS SMALL")    