ams = int(input("Enter a number: "))
n = ams
kiran= len(str(ams))
r = 0
while n> 0:
    digit = n % 10
    r += digit ** kiran
    n //= 10
if r == ams:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
