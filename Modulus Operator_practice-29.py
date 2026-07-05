#  Use Modulus Operator 
x = int(input("enter first Nuber"))
y = int(input("enter second Nuber"))
reminder = x % y 
print(reminder)

# Practical use of modulus operator: Converting seconds to minutes and seconds 
total_second = int(input("enter total second:"))
minuts = total_second // 60
remaining_second = total_second % 60 
print(total_second,"second is equal to:", minuts, "minuts and", remaining_second,"second")
