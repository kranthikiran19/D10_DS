num=int(input("ENTER A NUMBER :"))
x=1
sum=0
while x<=num//2:
    if num%x==0:
        print(x)
        sum+=x
    x+=1
if sum==num:
    print('IT IS A PERFECT NUMBER')
else:
    print("IT IS NOT A PERFECT NUMBER")            
    