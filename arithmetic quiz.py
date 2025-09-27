import random
name=input("Enter your name")
score=0
for i in range(10):
    num1=random.randint(1,100)
    num2=random.randint(1,100)
    op=random.choice(["+","-","//","*","%"])
    exp=str(num1)+op+str(num2)
    ans=eval(exp)
    Q=exp+"=?"
    print(Q)
    a=eval(input("Enter your answer"))
    if(a==ans):
        score+=1
    else:
        pass
    input("Press any key to continue")
print(name," your score is: ", score)
           
