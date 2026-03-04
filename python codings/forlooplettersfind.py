str1=input("enter a word :")
dict1={}
for x in str1:
    if x in dict1:
        dict1[x]+=1
    else:
        dict1[x]=1
print(dict1)