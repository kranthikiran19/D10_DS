list1=['apple','banana','SOME','WELCOME']
l1=[]
for var in list1:
    if var==var.lower():
       # print(var.upper())
       l1+=[var.upper()]
    else:
        #print(var.lower())
        l1+=[var.lower()]
print(l1)               
