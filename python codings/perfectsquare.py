num=int(input("ENTER A NUMBER :"))
x=1
is_perfect_square=False
while x<=num//2:
    if x==num*num:
       print(x)
    x+=1
if is_perfect_square:
    print("IT IS NOT A PERFECT SQUARE")
else:
    print("ITS A PERFECT SQUARE")           
    