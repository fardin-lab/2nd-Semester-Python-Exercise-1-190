num1 = int(input("Enter a Number :"))
num2 = int(input("Enter another Number:"))

if num1 < num2:
    print("Smallest Number is : ", num1)
else:
    print("Smallest number is :",num2)

"""practice"""
smallest = min(num1,num2)
print("smallest number by 'min()'is :",smallest)
