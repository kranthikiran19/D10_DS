num=1231
num1=num
rev=0
while num>0:
    ld=num%10
    rev=rev*10+ld
    num=num//10
print(rev)
if rev==num1:
    print("it's palindrome")
else:
    print("not palindrome")    