a = int(input("Enter firsr side lenght of Triangle :"))
b = int(input("Enter second side lenght of Triangle :"))
c = int(input("Enter thired side lenght of Triangle :"))
if( a + b > c ) and (b + c > a) and (a + c > b) :
    print ("It is valid for triangle")
else:
    print("It is not valid for triangle")
