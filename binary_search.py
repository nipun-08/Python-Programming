lst=[]
n=int(input("Enter the limit of list"))
for i in range(n):
    a=int(input(f"Enter the element at {i}th position "))
    lst.append(a)
lst.sort()
print(lst)
ele=int(input("Enter the element to search "))
low=0
high=n-1
while(low<=high):
    mid=(low+high)//2
    if(lst[mid]==ele):
        print("Element found at index position",mid)
        break
    elif(ele<lst[mid]):
        high=mid-1
    else:
        low=mid+1
else:
    print("Element not found")