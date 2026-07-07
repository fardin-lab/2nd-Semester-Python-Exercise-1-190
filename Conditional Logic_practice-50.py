year = int(input("Ente a Year : "))
if (year % 400 == 0 ) or (year %4 ==0 and year !=100 ):
    print("Leap Year")
else:
    print ("Not Leap Year")
    """practice"""
    
    P_y = 2026
    if (P_y % 400 == 0) or (P_y % 4 == 0 and P_y % 100 != 0 ):
        print( P_y," Is leap Year" )
    else :
        print("Is not leap Year ")
