a=int(input("ENTER AN ANGLE :"))
b=int(input("ENTER AN ANGLE :"))
c=int(input("ENTER AN ANGLE :"))
if a+b+c==180 :
    print("IT IS A VALID TRIANGLE")
    if(a==b==c):
        print("IT IS A EQUALATRIAL TRIANGLE")
    elif(a==b or b==c or c==a):
        print("IT IS A ISOSCELES TRIANGLE")
    else:
        print("IT IS A SCALENE TRIANGLE")
else:
    print("IT IS NOT A VALID TRIANGLE")                