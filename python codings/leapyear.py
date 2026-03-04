year=int(input("PLEASE ENTER A YEAR :"))
if (year%400==0):
    print(f"{year} IS A LEAP YEAR")
elif (year%100==0):
    print(f"{year} IS NOT A LEAP YEAR")
elif (year%4==0):
    print(f"{year} IS A LEAP YEAR") 
else :
    print("IT IS NOT A LEAP YEAR")            