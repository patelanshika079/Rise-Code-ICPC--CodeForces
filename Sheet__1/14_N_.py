letter=input()

if letter.isupper():

    letter=letter.lower()
    print(letter)

else:
    if letter.islower():
        letter=letter.upper()
        print(letter)