#AND opoerater
age =int(input("Enter your age:"))
has_ID =input("Do you have ID card..? " ) == "yes"

Can_enter = (age >= 18) and (has_ID)
print("can enter restrict ariea [age is +=18 and has id] ->", Can_enter)

#OR operater
discount = (age < 12 ) or ( age < 64 )
print( "Eligible for the discount :",discount)
 
 #NOT
print( "is not Eligible for discount:", not discount)
