#Write a program with a user defined function with string as a parameter which replaces all vowels in the string with '*'.
a = input("Enter string: ")
i = 0
l = len(a)
character =  ""

while i < l+1:
    if character == ["a","e","i","o","u","A","B","I","O","U"]:
        a.replace(character, "*")
    else:
        character = a
    i += 1
print(a)


        
