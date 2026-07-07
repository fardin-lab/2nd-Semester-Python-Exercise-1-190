char = input("Enter an Alphabet : ")
if ('a' <= char >= 'z') or ('A' <= char >= 'Z'):
    print(char," is alphabet")
else:
    print(char, "is not alphabet")

#shortcut
print(char ,"is alphabet" if char.isalpha() else "is not alphabet" )

