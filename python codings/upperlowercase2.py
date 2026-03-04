s='SOmETHinG'
l1=''
for var in s:
    if var==var.lower():
       # print(var.upper())
       l1+=var.upper()
    else:
        #print(var.lower())
        l1+=var.lower()
print(l1)  