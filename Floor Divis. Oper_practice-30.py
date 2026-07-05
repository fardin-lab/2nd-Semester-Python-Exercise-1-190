chocklets = int(input("enter the number of chocklets:"))
childrens = int(input("enter the number of children:"))
pre_child = chocklets // childrens #divition without decamal
remaining = chocklets % childrens

print("every children get :",pre_child ,"chocklet" )
print("remaining chocklet: ", remaining)


