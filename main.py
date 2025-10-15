#This program reverses a string entered by the user
string = input("Enter a word: ")
rev_string = ("")
for i in string:
    rev_string = i + rev_string
print("The word you entered:", string )
print("The word reversed: ", rev_string)