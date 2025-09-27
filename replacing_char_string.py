st=input("Enter the string: ")
first=st[0]
newst=st[0]
for i in st[1:]:
    if(i==first):
        newst+='$'
    else: 
        newst+=i
print(newst)

        
    
    
