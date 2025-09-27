##a=int(input("Enter the number"))
##b=1
##while b<11:
##    print(a,"x",b,'=',a*b)
##    b+=1

##a=[1,2,3,4,5]
##b=0
##while b<len(a):
##    print(a[b])
##    b+=1

"Number guessing game"

import random
num=random.randint(1,100)
count=0
while True:
    count+=1
    a=int(input("Guess the number"))
    if(a<num):
        print("Low, try again..!")
    elif(a>num):
        print("High, try")  
    else:
        print("Yes you guessed it right in ",count,"try")
        break
        
    
