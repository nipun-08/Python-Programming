a=[1,2,3,4,5,6,7,8,9,10]
num=int(input("Enter number to search: "))
for b in a:
    if num==b:
        print("Number is in list")
        break

else:
    print("Num is not in lisr")
