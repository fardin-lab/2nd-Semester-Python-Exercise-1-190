## Finding largest among three numbers
a = float(input("Enter first number : "))
b = float(input("Enter second number :"))
c = float(input( "Enter third number :"))

if a > b and a > c :
    print("Largest number is: ", a )
elif b > c and b < c :
    print("Largest number is : ",b )
else :
    print("largest number is :", c )
