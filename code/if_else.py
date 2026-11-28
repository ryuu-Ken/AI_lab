

year = int(input("Enter your year: ")) 

if (year % 4 == 0):
    print("leap year")
elif(year % 100 != 0):
    print("no leap year")
elif(year % 400 == 0):
    print("leap year")
else:
    print("no leap year")