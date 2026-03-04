bill=int(input("ENTER NUMBER OF UNITS CONSUMED :"))
total=0
if (bill<=100):
    total=bill*0
elif (bill<=300):
    total=100*0+((bill-100)*5)
else:
    total=100*0+100*5+((bill-200)*10)
print(f"TOTAL BILL AMOUNT OF THIS MONTH RS:{total}")