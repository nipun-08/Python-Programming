str=input("Enter the string")
for i in str:
    if(65<=ord(i)<92):
        b=chr(ord(i)+32)
        print(b,end="")
    else: 
        print(i,end="")
        


