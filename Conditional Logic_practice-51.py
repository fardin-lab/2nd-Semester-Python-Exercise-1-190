marks = int(input("Ente your marks:"))
if (marks < 0 or marks > 100 ):
    print("Invalid marks entered!")
elif (marks >= 80 ):
    print("You get A+")
elif (marks >= 70 ):
    print("You get A")
elif (marks >= 60):
    print("You get A-")
elif (marks >= 50):
    print("You get B")
elif (marks >= 40):
    print("You get C")
elif (marks >= 33):
    print("You get D ")
else :
    print("You ger F [fail]")

