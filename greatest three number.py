a=int(input("first: "))
b=int(input("Second: "))
c=int(input("Third: "))
if(a>b):
    if(a>c):
        print(a," is greatest")
    else:
        print(c," is greatest")
elif(b>a):
    if(b>c):
        print(b, " is greatest")
    else:
        print(c," is greatest")
        
