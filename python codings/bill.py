bill=int(input("ENTER NUMBER OF UNITS CONSUMED :"))
total=0
if (bill<=100):
    total=bill*2
elif (bill<=200):
    total=100*2+((bill-100)*3)
else:
    total=100*2+100*3+((bill-200)*5)
print(f"TOTAL BILL AMOUNT OF THIS MONTH RS:{total}")            