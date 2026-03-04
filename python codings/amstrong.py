num=int(input("ENTER A NUMBER :"))
num1=num
sum=0
while num>0:
    ld=num%10
    sum+=ld**3
    num=num//10
print(sum)
if sum==num1:
    print("it is amstrong")
else:
    print("it is not a amstrong")    
