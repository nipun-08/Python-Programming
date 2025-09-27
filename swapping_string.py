#Program to swap first two and last two characets in a string
st=input("Enter the string: ")
if(len(st)>4):
    b=st[-2:]
    c=st[:2]
    d=st[2:-2]
    new=b+d+c
    print("After swapping first two and last two character, new string= ",new)
else:
    print("Enter string of more than 4 characters")