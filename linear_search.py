n=int(input("Enter the limit"))
lst=[]
count=0
for i in range(n):
    a=int(input(f"Enter the element at {i}th position "))
    lst.append(a)
search=int(input("Enter the element to search"))
for i in lst:
    if(search==i):
        print("Element found at index pos: ",lst.index(i))
        count=1
        break
    else: 
        pass
if(count==0):
    print("No such element exist in the list")
