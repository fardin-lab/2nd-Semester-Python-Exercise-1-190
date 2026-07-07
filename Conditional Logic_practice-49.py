x = float(input("Enter first number : "))
y = float(input("Enter second number : "))
z = float(input("Enter third number : "))

if x < y and x < z :
    print("smallest number is  :", x )
elif y < z and y < x :
    print("smallest number is : ", y )
else :
    print("smallest number is : ", z )